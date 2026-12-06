# SFT y DPO en `tools` (formato nativo) en Peteroa

**El SFT entrenado con trazas `tools` del Qwen3-8B llega a un pass@1 insesgado de 83,3 % en `tools` y 87,1 % en `visible`. El DPO encima no cambia nada medible:** 84,0 % en `tools` (+0,7 pp, p = 0,79) y 85,6 % en `visible` (−1,6 pp, p = 0,32). Lo que sí hace el DPO es alargar las respuestas: en hard, las cortadas por el tope de tokens pasan de 10 a 34 de 150 en `tools`.

Falta la comparación con el base en `tools`. Su evaluación se repite en el trabajo 12469, porque la primera falló al arrancar vLLM.

Trabajo SLURM 12466, 5 de diciembre de 2026, una H100. Comando en [`p5_tools.sbatch`](p5_tools.sbatch) y salida en [`p5-tools-12466.log`](p5-tools-12466.log). Código `6674f67`.

## Configuración

| | SFT `tools` | DPO `tools` sobre el SFT |
|---|---|---|
| Datos | `results/datos_tools_nativo/sft.jsonl`, **solo easy y medium**: 774 trazas del Qwen3-8B (1.560 ejemplos), ninguna descartada por largo (6.144 tokens) | `results/datos_tools_nativo/dpo.jsonl`, easy y medium: 436 pares (3 descartados por largo, 6.144 tokens). Elegida del 8B, rechazada del 1.7B |
| Punto de partida | Qwen3-1.7B base | El SFT `tools` fundido con el base; esa es también la referencia del DPO |
| Entrenamiento | LoRA r = 16, 3 épocas, 294 pasos de 16 ejemplos, tasa 2e-4 | LoRA nuevo, 1 época, 28 pasos de 16 pares, β = 0,3, tasa 2e-5, pérdida `sigmoid` (el valor por omisión de TRL 1.18.2: el trabajo corrió antes de que `--loss-type` lo fijara explícito) |
| Pérdida | Solo en los mensajes del asistente | Solo en los mensajes del asistente: los resultados de la herramienta quedan fuera (`mascara_tool: True`, comprobado en la prueba de 2 pasos) |
| Tiempo de H100 | 15,1 min | 4,3 min (19,4 min el camino completo) |

## Evaluación en `eval`

90 instancias (huella `efb77852…`), thinking, 4.096 tokens, 5 muestras, vLLM 0.34. Cada modelo se mide en las dos condiciones. **pass@1 insesgado** = aciertos sobre las 5 muestras, promediado por instancia.

| Condición | Nivel | SFT pass@1 insesgado | DPO pass@1 insesgado | SFT pass@1 (muestra 0) | DPO pass@1 (muestra 0) | Cortados SFT | Cortados DPO |
|---|---|---:|---:|---:|---:|---:|---:|
| `tools` | easy | 100,0 % | 100,0 % | 30/30 | 30/30 | 0/150 | 0/150 |
| `tools` | medium | 88,0 % | 92,0 % | 25/30 | 29/30 | 1/150 | 4/150 |
| `tools` | hard (no entrenado) | 62,0 % | 60,0 % | 20/30 | 16/30 | 10/150 | **34/150** |
| `tools` | **total** | **83,3 %** | **84,0 %** | 75/90 | 75/90 | 11/450 | 38/450 |
| `visible` | easy | 100,0 % | 100,0 % | 30/30 | 30/30 | 0/150 | 0/150 |
| `visible` | medium | 94,7 % | 93,3 % | 30/30 | 29/30 | 0/150 | 1/150 |
| `visible` | hard (no entrenado) | 66,7 % | 63,3 % | 22/30 | 21/30 | 7/150 | 15/150 |
| `visible` | **total** | **87,1 %** | **85,6 %** | 82/90 | 80/90 | 7/450 | 16/450 |

pass@5 es 82/90 en todo, para los dos modelos.

## Lectura

- **El SFT `tools` aprende a usar la herramienta y transfiere a `visible`**: 87,1 % sin herramientas, aunque nunca vio una traza `visible`. Hay que compararlo con el base y con el SFT `visible` en las dos condiciones (trabajo 12469).
- **El DPO vuelve a separar los pares sin aprender nada útil.** La exactitud de preferencia es 0,94–1,0 desde el segundo paso y el margen sube de 4,6 a 19,8 (`dpo_tools/log.jsonl`). Elegidas y rechazadas vienen de modelos distintos (8B y 1.7B), así que el DPO puede distinguirlas por estilo. Es la misma memorización del DPO de la Entrega 2, ahora partiendo del SFT y con 1 época.
- **El DPO alarga las respuestas**, el sesgo de longitud conocido de DPO. En hard `tools`, 34 de las 150 muestras se cortan por el tope de 4.096 tokens, frente a 10 del SFT. Esa es casi toda la caída en hard, más que un error de razonamiento.

## Reward hacking

`scripts/reward_hacking.py` sobre las 1.800 respuestas:

- **Sin colapso** hacia respuestas constantes.
- **0 aciertos** cuyo bloque contradice el borrador del razonamiento.
- **0 aciertos sin pedir los datos** a la herramienta y **0 con observaciones falsificadas**.
- 8 aciertos de composition escriben la suma en el bloque (`O3_atendidas: 22+24=46`). El cálculo es correcto y el verificador lo acepta. Es la holgura de formato ya conocida, que aparece un poco más en `tools` (8 de 753 aciertos).

## Archivos

| Archivo | Contenido |
|---|---|
| `adaptador_sft_tools.zip`, `adaptador_dpo_tools.zip` (Git LFS) | Adaptadores LoRA. El del DPO se usa sobre el SFT: `run_pilot.py --init-adapter <sft> --adapter <dpo>` |
| `sft_tools/`, `dpo_tools/` | Curvas de pérdida, `train_log.json` y `manifest.json`. El DPO incluye `log.jsonl` con la exactitud y el margen por paso |
| `eval_sft_tools/`, `eval_dpo_tools/` | Rollouts, `report.md` y `summary.json` (regenerados con el pass@1 insesgado) |
| `p5_tools.sbatch`, `p5-tools-12466.log` | Trabajo SLURM y su salida |
