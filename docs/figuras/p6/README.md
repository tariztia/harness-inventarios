# Figuras y tablas de la evaluación unificada (P6)

Generadas con `python scripts/figuras_p6.py` (requiere matplotlib) a partir de los rollouts de `results/peteroa_e3/` y `results/sft_dpo_tools_peteroa/`, de las comparaciones pareadas `results/peteroa_e3/comparacion_*.json`, de los `train_log.json` y `log.jsonl` de cada entrenamiento y de las hojas de `results/auditoria_manual/`. El script comprueba que cada pass@1 total coincide con el `summary.json` de su carpeta.

Cada figura está en PNG (200 dpi) y en PDF. Las tablas están en [tablas.md](tablas.md) y en un CSV cada una, para pegarlas en Word. Cada modelo tiene el mismo color en todas las figuras; el base va siempre en gris.

## Leyendas propuestas

**`fig_p6_diagrama`** (`python scripts/diagrama_bloques.py`). Diagrama de bloques del proyecto, en cuatro franjas:

1. **Entorno:** el generador arma la instancia y su respuesta correcta (`expected`), que el modelo no ve. El modelo razona, en `tools` pide los datos con `get_inventory` (formato nativo de Qwen3, como máximo 2 rondas) y responde. El verificador asigna una recompensa de 0 o 1.
2. **Datos:** el mismo verificador filtra las trazas de Qwen3-8B y Qwen3-1.7B sobre `train`. Con ellas se arman las trazas SFT y los pares DPO.
3. **Entrenamiento:** SFT, GRPO (con el verificador como recompensa) y DPO, con LoRA y solo easy y medium.
4. **Evaluación:** se evalúan los caminos.

**`fig_p6_pass1_dificultad`.** pass@1 insesgado por nivel de dificultad para los cinco caminos y el SFT con trazas `tools`, evaluados con herramientas (izquierda) y con los datos a la vista (derecha). Los caminos se entrenaron con easy y medium, así que hard es un nivel no visto. Las barras son el IC95 sobre las 30 instancias de cada nivel, con 5 muestras por instancia.

**`fig_p6_transferencia`.** pass@1 insesgado de los 9 modelos en `visible` (eje x) y en `tools` (eje y), con IC95 en ambos ejes. Los modelos entrenados con trazas `visible` mejoran en `visible`, pero en `tools` quedan donde está el base. Los entrenados con trazas `tools` mejoran en las dos condiciones.

**`fig_p6_comparaciones`.** Diferencias pareadas por instancia en pass@1 insesgado, en puntos porcentuales, con su IC95. Arriba, cada camino contra el base. Abajo, la ablación, donde cada fila cambia un solo factor. Punto relleno: p < 0,05 en la prueba exacta de cambio de signo. No hay corrección por multiplicidad.

**`fig_p6_grpo`.** Recompensa media (izquierda) y fracción de grupos sin señal (derecha) en los tres GRPO. Un grupo no tiene señal cuando sus 8 respuestas reciben la misma recompensa y no hay gradiente. El GRPO desde el SFT parte con casi todo resuelto: el 82 % de sus grupos no tiene señal. Agregar medium y hard sobre SFT (todo) baja esa fracción a 61 %, pero no mejora la evaluación (`fig_p6_comparaciones`).

## Qué muestran las tablas

1. **Tablas 1a y 1b:** resultados por condición, con dificultad, IC95, diferencia con el base, pass@5 y fallos por tope de tokens. El SFT → DPO tiene 47 fallos cortados en `tools` y el SFT, 16.
2. **Tabla 2:** las comparaciones de `fig_p6_comparaciones`, en números.
3. **Tabla 3:** presupuesto en minutos de H100 de entrenamiento. SFT (todo) → GRPO M+H se pasa del tope de 70 min por 16,6 min. Es una corrida del ciclo de iteración, no uno de los cinco caminos.
4. **Tabla 4:** uso de la herramienta en `tools`. Ayuda a explicar por qué los SFT con trazas `visible`, y los modelos que parten de ellos, no mejoran en `tools`.
   - Entre el 18 y el 36 % de sus respuestas pasan de las 2 rondas permitidas, frente al 11 % del base y el 0 % del SFT `tools`.
   - Solo entre el 77 y el 85 % de sus llamadas son válidas, frente al 96 % del base y el 98 % del SFT `tools`.
   - El GRPO desde el base usa la herramienta como el base: 12 % pasa de las 2 rondas y el 94 % de sus llamadas son válidas.
5. **Tabla 5:** grupos sin señal y recompensa al inicio y al final de cada GRPO.
6. **Tabla 6:** auditoría de aciertos según la primera lectura de Claude. Hay que reemplazarla por la cifra humana cuando el equipo complete `results/auditoria_manual/`.

## Pendiente

- Agregar `test` cuando termine `test_final` (trabajo 12502).
- `../figura1_flujo.png` es el diagrama de la Entrega 2. Para el paper se usa `fig_p6_diagrama`.
