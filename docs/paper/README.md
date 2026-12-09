# Paper final (BORRADOR)

> **Esto es un borrador: hay que revisarlo harto antes de entregarlo.**
> Lo escribió Claude a partir de los resultados del repo; el equipo todavía no lo ha leído completo.

Formato: plantilla del curso (`nips01e.sty`) a doble columna. Máximo 7 páginas sin contar referencias.

## Pendientes conocidos

- Lo que está en **rojo** en el PDF (`\pendiente{...}`):
  - cifra de la auditoría manual (hoy dice 426/450, que fue una primera lectura de Claude, no del equipo).
- ~~Revisar todas las cifras contra los resultados~~: hecho el 7-dic sobre la versión de los nueve modelos (recalculadas desde los rollouts) y reaplicado el 9-dic sobre la versión con el SFT mixto. Las cifras nuevas (SFT mixto, GRPO con vLLM, PFLOPs, costo de los datos) no se revisaron. PDF recompilado el 9-dic con TinyTeX (pdfTeX): cuerpo en 7 páginas.
- Revisar las referencias (`references.bib`): se armaron de memoria y no se verificaron en línea.
- Confirmar con el ayudante si el anexo (2 páginas) cuenta para el límite de 7.
- Título y redacción en general: abiertos a cambios.

## Compilar

- Local: `latexmk -pdf paper.tex`
- Overleaf: subir `paper.tex`, `references.bib`, `nips01e.sty` y la carpeta `figs/` (New Project → Upload Project).
