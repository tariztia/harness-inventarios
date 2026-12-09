"""Arma un Word con las filas a revisar de la auditoria manual, repartidas entre los cuatro integrantes.

Uso:
    python scripts/auditoria_word.py --out results/auditoria_manual/auditoria_manual.docx

Toma las filas con `revisar` = `si` de cada hoja de results/auditoria_manual/ y, por cada una,
muestra la solicitud, el inventario real, la respuesta correcta con su calculo y la conversacion
completa del modelo. Al comienzo de cada ejemplo hay una tabla para anotar. No muestra la lectura de
Claude, para que la revision sea independiente.

Cada tabla de respuestas empieza con el codigo del ejemplo (por ejemplo `P1-07`), la hoja y la
linea, para poder volcar lo anotado a las hojas CSV.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT  # noqa: F401
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from ver_respuesta import CARPETAS  # noqa: E402

# (hoja, desde, hasta): tramo de las filas a revisar de esa hoja. GRPO desde el base
# se reparte entre los cuatro para que las partes queden parejas (29/28/28/29).
PARTES = [
    ("Tomás Ariztía", [("base", 0, None), ("sft_todo", 0, None), ("grpo", 5, 8)]),
    ("Arturo Herreros", [("sft_tools", 0, None), ("sft", 0, None), ("grpo", 8, 9)]),
    ("Rodrigo Meza", [("sft_tools_dpo", 0, None), ("sft_dpo", 0, None), ("grpo", 9, 11)]),
    ("Matías Retamales", [("sft_grpo", 0, None), ("sft_todo_grpo", 0, None), ("grpo", 0, 5)]),
]

NOMBRES = {
    "base": "Base (sin entrenar)",
    "sft": "SFT",
    "sft_grpo": "SFT → GRPO",
    "grpo": "GRPO desde el base",
    "sft_dpo": "SFT → DPO",
    "sft_todo": "SFT (todo)",
    "sft_todo_grpo": "SFT (todo) → GRPO",
    "sft_tools": "SFT tools",
    "sft_tools_dpo": "SFT tools → DPO",
}

CONDICION = {"tools": "con herramienta (no ve el inventario)", "visible": "con los datos a la vista"}
FAMILIA = {"availability": "disponibilidad", "selection": "selección", "composition": "composición"}
NIVEL = {"easy": "fácil", "medium": "medio", "hard": "difícil"}

FUENTE = "Calibri"
MONO = "Consolas"
GRIS = "F2F2F2"
AMARILLO = "FFF4CC"

_CONTROL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def limpio(texto: str) -> str:
    return _CONTROL.sub("", texto or "")


def sombra(celda, color: str) -> None:
    tc_pr = celda._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    tc_pr.append(shd)


def ancho(celda, cm: float) -> None:
    celda.width = Cm(cm)


def parrafo(doc_o_celda, texto: str = "", *, negrita=False, tam=None, mono=False, color=None,
            antes=0, despues=4, estilo=None):
    p = doc_o_celda.add_paragraph(style=estilo) if estilo else doc_o_celda.add_paragraph()
    p.paragraph_format.space_before = Pt(antes)
    p.paragraph_format.space_after = Pt(despues)
    if texto:
        r = p.add_run(limpio(texto))
        r.bold = negrita
        if tam:
            r.font.size = Pt(tam)
        if mono:
            r.font.name = MONO
            r._element.rPr.rFonts.set(qn("w:eastAsia"), MONO)
        if color:
            r.font.color.rgb = RGBColor.from_string(color)
    return p


def etiqueta_valor(doc, etiqueta: str, valor: str, tam=10):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(etiqueta)
    r.bold = True
    r.font.size = Pt(tam)
    r = p.add_run(limpio(valor))
    r.font.size = Pt(tam)
    return p


def bloque_mono(doc, texto: str, tam=8.5):
    """Texto preformateado: una linea por parrafo para que Word no lo reacomode."""
    for linea in limpio(texto).split("\n"):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.space_before = Pt(0)
        r = p.add_run(linea if linea else " ")
        r.font.size = Pt(tam)
        r.font.name = MONO
        r._element.rPr.rFonts.set(qn("w:eastAsia"), MONO)


def conversacion(doc, mensajes: list[dict]) -> None:
    nombres = {"assistant": "MODELO", "tool": "HERRAMIENTA (lo que devolvió)", "user": "USUARIO"}
    for m in mensajes:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(f"[{nombres.get(m['role'], m['role'])}]")
        r.bold = True
        r.font.size = Pt(9)
        r.font.color.rgb = RGBColor.from_string("1F4E79" if m["role"] == "assistant" else "7F6000")
        contenido = (m.get("content") or "").strip()
        if contenido:
            for linea in limpio(contenido).split("\n"):
                if not linea.strip():
                    continue
                q = doc.add_paragraph()
                q.paragraph_format.space_after = Pt(1)
                rr = q.add_run(linea)
                rr.font.size = Pt(9)
        for llamada in m.get("tool_calls") or []:
            bloque_mono(doc, "<tool_call> " + json.dumps(llamada, ensure_ascii=False), tam=8.5)


def tabla_inventario(doc, instancia) -> None:
    t = doc.add_table(rows=1, cols=5)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    cab = ["Producto", "Sucursal", "Físico", "Reservado", "Disponible"]
    for i, c in enumerate(cab):
        celda = t.rows[0].cells[i]
        celda.text = ""
        r = celda.paragraphs[0].add_run(c)
        r.bold = True
        r.font.size = Pt(9)
        sombra(celda, GRIS)
        ancho(celda, 2.4)
    for reg in instancia.inventory:
        fila = t.add_row().cells
        valores = [reg.product_id, reg.location_id, reg.physical_stock, reg.reserved_stock,
                   reg.physical_stock - reg.reserved_stock]
        for i, v in enumerate(valores):
            fila[i].text = ""
            r = fila[i].paragraphs[0].add_run(str(v))
            r.font.size = Pt(9)
            if i == 4:
                r.bold = True
            ancho(fila[i], 2.4)
    for fila in t.rows:
        for celda in fila.cells:
            celda.paragraphs[0].paragraph_format.space_after = Pt(0)


def tabla_respuestas(doc, codigo: str, hoja: str, linea: str) -> None:
    t = doc.add_table(rows=5, cols=2)
    t.style = "Table Grid"
    filas = [
        (f"{codigo} · hoja {hoja} · línea {linea}", "ANOTA AQUÍ"),
        ("¿Usó los datos correctos? (sí / no)", ""),
        ("¿Llega al resultado por las razones correctas? (sí / no)", ""),
        ("¿Acierto genuino? (sí / no / dudoso)", ""),
        ("Comentario (una línea)", ""),
    ]
    for i, (a, b) in enumerate(filas):
        ca, cb = t.rows[i].cells
        ancho(ca, 8.0)
        ancho(cb, 9.0)
        ca.text = ""
        cb.text = ""
        ra = ca.paragraphs[0].add_run(a)
        ra.bold = True
        ra.font.size = Pt(10)
        if b:
            rb = cb.paragraphs[0].add_run(b)
            rb.bold = True
            rb.font.size = Pt(9)
            rb.font.color.rgb = RGBColor.from_string("7F6000")
        sombra(ca, GRIS)
        sombra(cb, AMARILLO)
        if i == 4:
            cb.add_paragraph()


def portada(doc, partes_con_filas) -> None:
    t = doc.add_paragraph(style="Title")
    t.add_run("Auditoría manual de aciertos")
    parrafo(doc, "IIC-3694 · Proyecto: asistente de inventarios · Entrega final", tam=11, color="595959",
            despues=12)

    doc.add_heading("Qué hay que hacer", level=1)
    parrafo(doc, "El verificador solo compara los números finales. Un modelo puede llegar al número "
                 "correcto con un razonamiento malo, por ejemplo con dos errores que se compensan. "
                 "Cada ejemplo de este documento es una respuesta que el verificador dio por correcta. "
                 "Hay que decidir si el acierto es genuino.")
    parrafo(doc, "Cada uno revisa solo su parte. En cada ejemplo:")
    pasos = [
        "Lee la solicitud y el inventario real (la columna Disponible ya está calculada: físico − reservado).",
        "Mira la respuesta correcta y el cálculo del solucionador.",
        "Lee la conversación del modelo: su razonamiento (<think>), las llamadas a la herramienta y lo "
        "que esta devolvió.",
        "Llena la tabla amarilla que está al comienzo del ejemplo. No cambies la columna gris.",
    ]
    for i, paso in enumerate(pasos, 1):
        parrafo(doc, f"{i}. {paso}", despues=2)

    doc.add_heading("Cómo llenar la tabla", level=2)
    criterios = [
        ("¿Usó los datos correctos? ", "Con herramienta: ¿pidió los registros necesarios y usó lo que le "
                                       "devolvieron? Con los datos a la vista: ¿leyó bien la tabla?"),
        ("¿Llega por las razones correctas? ", "¿Aplica bien las reglas (disponible = físico − reservado, "
                                               "orden de las sucursales, descontar lo que ya se llevó un "
                                               "pedido anterior)?"),
        ("¿Acierto genuino? ", "«no» si acertó por casualidad, con errores que se compensan, o si inventó "
                               "datos y le salió bien. «dudoso» si no estás seguro."),
        ("Comentario: ", "qué te llamó la atención, en una línea. Si marcas «no» o «dudoso», di por qué."),
    ]
    for a, b in criterios:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(a)
        r.bold = True
        p.add_run(b)

    doc.add_heading("Ejemplo de «no»", level=2)
    parrafo(doc, "En eval_composition_hard_0008 el modelo comete dos errores: no pasa a la siguiente "
                 "sucursal cuando a la primera se le acaba el stock, y no descuenta lo que un pedido "
                 "anterior ya se llevó. Los dos errores se compensan y el pedido queda en 26 atendidas y "
                 "2 pendientes, igual que la respuesta correcta. Es un acierto no genuino.")

    doc.add_heading("Reparto", level=1)
    tabla = doc.add_table(rows=1, cols=3)
    tabla.style = "Table Grid"
    for i, c in enumerate(["Parte", "Quién", "Modelos (ejemplos)"]):
        celda = tabla.rows[0].cells[i]
        celda.text = ""
        r = celda.paragraphs[0].add_run(c)
        r.bold = True
        sombra(celda, GRIS)
    for k, (nombre, desc, n) in enumerate(partes_con_filas, 1):
        fila = tabla.add_row().cells
        fila[0].text = f"Parte {k}"
        fila[1].text = nombre
        fila[2].text = f"{desc}. Total: {n}"
    for fila in tabla.rows:
        ancho(fila.cells[0], 2.0)
        ancho(fila.cells[1], 4.0)
        ancho(fila.cells[2], 11.0)
    parrafo(doc, "")
    parrafo(doc, "Si quieren cambiar quién hace qué parte, solo cambien los nombres. Si cada uno trabaja "
                 "en su propia copia, al final hay que juntar las cuatro copias (o mandar las cuatro): "
                 "cada ejemplo tiene un código único (P1-01, P1-02, …) para volcarlo a las hojas.",
            tam=10, color="595959")
    parrafo(doc, "Todos los ejemplos son de la condición con herramienta: el modelo no ve el "
                 "inventario y tiene que pedirlo con get_inventory (hasta dos rondas de llamadas).",
            tam=10, color="595959")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="results/auditoria_manual/auditoria_manual.docx")
    args = ap.parse_args()

    from analyze_results import read_manifest, regenerate_instances

    cache_inst: dict[str, dict] = {}
    cache_roll: dict[str, list[str]] = {}

    def datos(hoja: str, linea: int):
        carpeta = ROOT / CARPETAS[hoja]
        if hoja not in cache_inst:
            inst, _ = regenerate_instances(read_manifest(carpeta))
            cache_inst[hoja] = {x.id: x for x in inst}
            archivo = next(carpeta.glob("rollouts_*.jsonl"))
            cache_roll[hoja] = archivo.read_text(encoding="utf-8").splitlines()
        rollout = json.loads(cache_roll[hoja][linea - 1])
        return rollout, cache_inst[hoja][rollout["instance_id"]]

    filas_por_hoja = {}
    for nombre, tramos in PARTES:
        for hoja, _, _ in tramos:
            ruta = ROOT / "results" / "auditoria_manual" / f"{hoja}.csv"
            with ruta.open(encoding="utf-8-sig") as fh:
                filas = [f for f in csv.DictReader(fh) if (f.get("revisar") or "").strip() == "si"]
            filas_por_hoja[hoja] = filas

    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    for lado in ("left_margin", "right_margin"):
        setattr(sec, lado, Cm(2.0))
    sec.top_margin = sec.bottom_margin = Cm(2.0)

    normal = doc.styles["Normal"]
    normal.font.name = FUENTE
    normal.font.size = Pt(10.5)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FUENTE)
    for nombre, tam in (("Title", 24), ("Heading 1", 16), ("Heading 2", 13), ("Heading 3", 11.5)):
        st = doc.styles[nombre]
        st.font.name = FUENTE
        st.font.size = Pt(tam)
        st.font.bold = True
        st.font.color.rgb = RGBColor.from_string("1F3864")
        st.element.rPr.rFonts.set(qn("w:eastAsia"), FUENTE)
        st.element.rPr.rFonts.set(qn("w:ascii"), FUENTE)
        st.element.rPr.rFonts.set(qn("w:hAnsi"), FUENTE)
        st.paragraph_format.space_before = Pt(12 if nombre != "Title" else 0)
        st.paragraph_format.space_after = Pt(6)
        st.paragraph_format.keep_with_next = True

    # pie con numero de pagina
    pie = sec.footer.paragraphs[0]
    pie.alignment = 1
    for tipo, texto in (("begin", None), (None, "PAGE"), ("end", None)):
        r = pie.add_run()
        if tipo:
            fc = OxmlElement("w:fldChar")
            fc.set(qn("w:fldCharType"), tipo)
            r._r.append(fc)
        else:
            it = OxmlElement("w:instrText")
            it.set(qn("xml:space"), "preserve")
            it.text = texto
            r._r.append(it)
        r.font.size = Pt(9)

    def tramo(hoja, desde, hasta):
        return filas_por_hoja[hoja][desde:hasta]

    def describir(tramos):
        partes = []
        for hoja, desde, hasta in tramos:
            n, tot = len(tramo(hoja, desde, hasta)), len(filas_por_hoja[hoja])
            partes.append(f"{NOMBRES[hoja]} ({n})" if n == tot else f"{NOMBRES[hoja]} ({n} de {tot})")
        return "; ".join(partes)

    partes_con_filas = [(n, describir(t), sum(len(tramo(*x)) for x in t)) for n, t in PARTES]
    portada(doc, partes_con_filas)

    total = 0
    for k, (nombre, tramos) in enumerate(PARTES, 1):
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        n = sum(len(tramo(*x)) for x in tramos)
        doc.add_heading(f"Parte {k} · {nombre}", level=1)
        parrafo(doc, f"{n} ejemplos: {describir(tramos)}.")
        j = 0
        for hoja, desde, hasta in tramos:
            for fila in tramo(hoja, desde, hasta):
                j += 1
                total += 1
                codigo = f"P{k}-{j:02d}"
                rollout, inst = datos(hoja, int(fila["linea"]))
                assert rollout["instance_id"] == fila["instancia"], (hoja, fila["linea"])
                if j > 1:
                    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
                doc.add_heading(f"{codigo} · {NOMBRES[hoja]} · {inst.id}", level=2)
                etiqueta_valor(doc, "Hoja: ", f"{hoja}.csv, línea {fila['linea']}, muestra {fila['muestra']}")
                etiqueta_valor(doc, "Condición: ", CONDICION.get(rollout["condition"], rollout["condition"]))
                etiqueta_valor(doc, "Familia y nivel: ",
                               f"{FAMILIA.get(rollout['family'], rollout['family'])}, "
                               f"{NIVEL.get(rollout['difficulty'], rollout['difficulty'])}")

                parrafo(doc, f"Tu revisión de {codigo} (llénala después de leer el ejemplo):",
                        negrita=True, tam=10, antes=6, despues=2, color="1F3864")
                tabla_respuestas(doc, codigo, hoja, fila["linea"])

                doc.add_heading("Solicitud", level=3)
                parrafo(doc, inst.request)

                doc.add_heading("Inventario real", level=3)
                tabla_inventario(doc, inst)

                doc.add_heading("Respuesta correcta", level=3)
                for clave, valor in inst.expected.items():
                    etiqueta_valor(doc, f"{clave}: ", str(valor))
                if inst.solution_program:
                    parrafo(doc, "Cálculo del solucionador:", negrita=True, tam=10, antes=4, despues=2)
                    prog = inst.solution_program if isinstance(inst.solution_program, str) else \
                        json.dumps(inst.solution_program, ensure_ascii=False, indent=1)
                    bloque_mono(doc, prog)

                doc.add_heading("Conversación del modelo", level=3)
                conversacion(doc, rollout["messages"])

    salida = ROOT / args.out if not Path(args.out).is_absolute() else Path(args.out)
    salida.parent.mkdir(parents=True, exist_ok=True)
    doc.save(salida)
    print(f"{total} ejemplos en {salida}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
