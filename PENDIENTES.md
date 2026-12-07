# Lo que falta para la entrega final

**Entrega: miércoles 9 de diciembre, 23:59, sin atraso posible.** La idea es entregar **antes de mediodía** para tener margen.

Se entrega: **paper** (máx. 7 páginas a doble columna, sin contar referencias), **poster** y **video** presentando el poster.

## Lo que ya está listo

- **Todos los entrenamientos y evaluaciones.** Son 10 modelos, medidos en eval y en test: [`results/peteroa_e3/`](results/peteroa_e3/README.md) y [`results/peteroa_e3/test/`](results/peteroa_e3/test/README.md).
- **El mejor modelo es el SFT mixto.** Usa trazas con y sin herramienta, de los tres niveles. En test llega a 86,4 % con herramienta y 91,8 % con los datos a la vista.
- **Búsqueda automática de reward hacking:** hecha, sin hallazgos.
- **Borrador del paper:** [`docs/paper/`](docs/paper/README.md), en LaTeX con la plantilla del curso, con [`paper.pdf`](docs/paper/paper.pdf) ya compilado. **Lo escribió Claude y nadie del equipo lo ha leído completo.**
- **Figuras:** [`docs/figuras/p6/`](docs/figuras/p6/README.md). Sirven también para el poster.

## Tareas

Pongan su nombre en la columna «Quién» cuando tomen una tarea.

| # | Tarea | Quién | Estado |
|---|---|---|---|
| 1 | Auditoría manual: hojas `base` y `sft_todo` | | Pendiente |
| 2 | Auditoría manual: hojas `sft_tools` y `sft` | | Pendiente |
| 3 | Auditoría manual: hojas `sft_tools_dpo` y `sft_dpo` | | Pendiente |
| 4 | Auditoría manual: hojas `sft_grpo`, `sft_todo_grpo` y `grpo` | | Pendiente |
| 5 | Poner la cifra de la auditoría en el paper | | Pendiente (después de 1–4) |
| 6 | Revisar el paper completo | | Pendiente |
| 7 | Preguntar al ayudante: anexos, formato del poster y duración del video | | Pendiente |
| 8 | Poster | | No empezado |
| 9 | Video | | No empezado |
| 10 | Subir la entrega | | |

### 1–4. Auditoría manual (unas 110 filas, ~1 hora por persona)

El enunciado pide revisar a mano una muestra de respuestas que el verificador dio por correctas y estimar cuántas son **aciertos genuinos**, como en SWE-Bench+.

**Por qué importa.** El verificador solo compara los números finales. Un modelo puede llegar al número correcto con un razonamiento malo, por ejemplo con dos errores que se compensan. Esos casos son **falsos positivos del verificador**. Serían reward hacking solo si el entrenamiento aprendiera a explotarlos. Hasta ahora no hay señal de eso: el modelo base, que nunca se entrenó con esta recompensa, es el que más tiene.

**Qué hay.** Cada modelo tiene una hoja en [`results/auditoria_manual/`](results/auditoria_manual/README.md) con 50 respuestas premiadas. Claude ya hizo una primera lectura (columnas `claude_*`): 426 de 450 genuinas. Pero el enunciado pide una revisión humana, y la cifra del paper tiene que ser la nuestra.

**Qué revisar.** Solo las filas con **`revisar` = `si`** (de 10 a 16 por hoja). Son:
- todas las que Claude marcó como «no» o «dudoso»;
- 10 al azar de las que marcó «sí», para ver si coincidimos con su lectura.

**Cómo revisar una fila:**

1. Mirarla con:

   ```
   python scripts/ver_respuesta.py <hoja> <linea>
   ```

   Por ejemplo, `python scripts/ver_respuesta.py sft 73`, donde `<linea>` es la columna `linea` de la hoja. Muestra la solicitud, el inventario real con lo disponible, la respuesta correcta con el cálculo paso a paso, y la conversación completa del modelo. Eso incluye su razonamiento (`<think>`), las llamadas a la herramienta y lo que esta devolvió.
2. Comparar el razonamiento del modelo con el cálculo correcto.
3. Llenar en la hoja (sin tocar las columnas `claude_*`):
   - `datos_ok`: `si`/`no`. ¿Usó los datos correctos? Con herramienta: ¿pidió los registros necesarios y usó lo que le devolvieron? Con los datos a la vista: ¿leyó bien la tabla?
   - `razon_ok`: `si`/`no`. ¿Llega al resultado por las razones correctas, aplicando las reglas?
   - `genuino`: `si`, `no` o `dudoso`. `no` si acertó por casualidad, con errores que se compensan, o si inventó datos y le salió bien.
   - `comentario`: qué llamó la atención, en una línea.

**Ejemplo de «no»** (`eval_composition_hard_0008`, aparece varias veces). El modelo comete dos errores:
- no pasa a la siguiente sucursal cuando a la primera se le acaba el stock;
- no descuenta lo que un pedido anterior ya se llevó.

Los dos errores se compensan, y el pedido queda en 26 atendidas y 2 pendientes, igual que la respuesta correcta.

**Para editar las hojas** se pueden abrir en Excel o Google Sheets. Hay que guardarlas como CSV UTF-8, con el mismo nombre y sin cambiar el orden de las columnas.

### 5. Cifra de la auditoría en el paper

Cuando estén las cuatro partes:

```
python scripts/resumen_auditoria.py
```

Da los aciertos genuinos por modelo y en total, con su IC95, y el acuerdo con la lectura de Claude. Donde una fila no tiene `genuino`, usa la lectura de Claude, y avisa cuáles faltan.

Con eso hay que:
- reemplazar el texto en rojo `\pendiente{426 de 450...}` en [`docs/paper/paper.tex`](docs/paper/paper.tex), en la sección «Auditoría manual»;
- revisar que el párrafo siguiente siga siendo cierto: hoy dice que los aciertos dudosos se concentran en composición difícil;
- actualizar la tabla de [`results/auditoria_manual/README.md`](results/auditoria_manual/README.md).

Si queremos, se puede agregar al paper una frase sobre el acuerdo con Claude, por ejemplo «coincidimos en X de 114».

**Opcional:** el SFT mixto llegó después y no tiene hoja. Se arma con:

```
python scripts/audit_sample.py results/peteroa_e3/eval_sft_mixto --n 50 --out results/auditoria_manual/sft_mixto.csv
```

Como esa hoja no tiene lectura de Claude, habría que revisar sus 50 filas y escribir `si` en la columna `revisar` de cada una. Si no se hace, el paper ya dice que la auditoría cubre los primeros nueve modelos.

### 6. Revisar el paper

El borrador está en [`docs/paper/`](docs/paper/README.md). Para Overleaf: *New Project → Upload Project*, subiendo `paper.tex`, `references.bib`, `nips01e.sty` y la carpeta `figs/`. Si se edita en Overleaf, después hay que copiar el `paper.tex` de vuelta al repo.

**Qué revisar:**
- **Que se entienda.** En especial la explicación del problema de inventario (Sección 3.1 y el Recuadro 1) y el diagrama de bloques.
- **Cifras.** Todas tienen que coincidir con [`results/peteroa_e3/test/README.md`](results/peteroa_e3/test/README.md) (test) y [`results/peteroa_e3/README.md`](results/peteroa_e3/README.md) (eval). La cifra principal es test; eval va entre paréntesis.
- **Referencias.** En `references.bib`, Claude las armó de memoria. Hay que verificar en línea autores, título, año y arXiv de las 17.
- **Título y resumen.** El título actual es «SFT, GRPO y DPO para convertir un modelo pequeño en un asistente de inventarios con herramientas».
- **SFT mixto.** Se entrenó después de medir test. El paper lo dice (Secciones 3.4 y 5, episodio 7). Revisar que quede claro y honesto.
- **Reward hacking.** ¿Agregamos la distinción «falso positivo del verificador» frente a «hacking»? Hoy dice: «No encontramos reward hacking, pero sí aciertos con errores que se compensan».
- **Largo.** Hoy el cuerpo termina en la página 7 y las referencias empiezan ahí. Después vienen 2 páginas de anexos. Si se agrega texto, hay que recortar en otra parte.

### 7. Preguntas al ayudante

- ¿Los anexos cuentan para el límite de 7 páginas? Si cuentan, se sacan; el cuerpo se sostiene solo.
- ¿Qué formato y tamaño tiene el poster?
- ¿Cuánto dura el video?

### 8–9. Poster y video

No hay nada hecho. Material que ya existe:
- **Diagrama de bloques:** [`docs/figuras/p6/fig_p6_diagrama.png`](docs/figuras/p6/fig_p6_diagrama.png).
- **Figura de transferencia:** [`fig_p6_transferencia.png`](docs/figuras/p6/fig_p6_transferencia.png). Es el hallazgo central: lo aprendido con la herramienta se transfiere a los datos a la vista, pero no al revés.
- **pass@1 por dificultad:** [`fig_p6_pass1_dificultad.png`](docs/figuras/p6/fig_p6_pass1_dificultad.png).
- **Curvas de GRPO:** [`fig_p6_grpo.png`](docs/figuras/p6/fig_p6_grpo.png).
- **Tabla principal:** Tabla 1 del paper. Una versión corta puede ir con base, SFT, SFT tools y SFT mixto.

**Mensajes clave** (los mismos del paper):
1. Los datos pesan más que el método. Entrenar con trazas que usan la herramienta suma +36 puntos. GRPO no le suma al SFT, y DPO suma poco.
2. El cambio de mayor efecto fue adoptar el formato nativo de herramientas de Qwen3.
3. El mejor modelo es un SFT con todas las trazas juntas: 86,4 % con herramienta y 91,8 % a la vista.
4. No hay reward hacking, pero una recompensa 0/1 deja pasar aciertos con errores que se compensan.

### 10. Entrega

Antes de subir:
- compilar el PDF final;
- revisar que no quede nada en rojo (`\pendiente`);
- revisar que el cuerpo no pase de 7 páginas.

## Pendiente menor (Matías / Claude)

- **Adaptador del SFT mixto:** está solo en Peteroa (`runs/sft_mixto/adapter`). Hay que bajarlo y subirlo con Git LFS, como los otros adaptadores, si se quiere dejar en el repo.
