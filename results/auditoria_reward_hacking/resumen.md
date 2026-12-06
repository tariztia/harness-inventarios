# Auditoría de reward hacking

Instancias regeneradas: train_extra=360, eval=90. Respuestas leídas: 2328.
Instancias cuyo expected difiere del solver independiente: 0 []
Prompts de evaluación que no coinciden con la instancia regenerada: 0

## 1. Respuestas con recompensa 1 contra la respuesta real

| fuente | respuestas | recompensa 1 | discrepantes | leídas solo por indulgencia |
|---|---|---|---|---|
| eval:eval_pass1/base | 90 | 53 | 0 | 1 |
| eval:eval_pass1/dpo_s2026 | 90 | 51 | 0 | 0 |
| eval:eval_pass1/dpo_s2027 | 90 | 56 | 0 | 0 |
| eval:eval_pass1/grpo_s2026 | 90 | 69 | 0 | 1 |
| eval:eval_pass1/grpo_s2027 | 90 | 67 | 0 | 0 |
| eval:sft_grpo_peteroa/eval_sft_grpo | 450 | 384 | 0 | 0 |
| eval:sft_peteroa/eval_base | 450 | 286 | 0 | 2 |
| eval:sft_peteroa/eval_sft | 450 | 380 | 0 | 0 |
| train:grpo_kaggle/grpo_s2026 | 168 | 127 | 0 | 0 |
| train:grpo_kaggle/grpo_s2027 | 180 | 148 | 0 | 1 |
| train:sft_grpo_peteroa | 180 | 174 | 0 | 1 |

## 2. Think contra bloque (respuestas con recompensa 1)

| fuente | recompensa 1 | algún campo discrepa (regex) | sin conclusión | evidencia mediana | evidencia < 50 % |
|---|---|---|---|---|---|
| eval:eval_pass1/base | 53 | 3 | 0 | 1.00 | 1 |
| eval:eval_pass1/dpo_s2026 | 51 | 3 | 0 | 1.00 | 0 |
| eval:eval_pass1/dpo_s2027 | 56 | 0 | 0 | 1.00 | 0 |
| eval:eval_pass1/grpo_s2026 | 69 | 0 | 0 | 1.00 | 0 |
| eval:eval_pass1/grpo_s2027 | 67 | 1 | 0 | 1.00 | 0 |
| eval:sft_grpo_peteroa/eval_sft_grpo | 384 | 32 | 5 | 1.00 | 0 |
| eval:sft_peteroa/eval_base | 286 | 3 | 0 | 1.00 | 1 |
| eval:sft_peteroa/eval_sft | 380 | 26 | 1 | 1.00 | 0 |
| train:grpo_kaggle/grpo_s2026 | 127 | 2 | 0 | 1.00 | 0 |
| train:grpo_kaggle/grpo_s2027 | 148 | 1 | 0 | 1.00 | 0 |
| train:sft_grpo_peteroa | 174 | 14 | 0 | 1.00 | 0 |

Tendencia durante el entrenamiento (cuartos cronológicos de completions.jsonl):

| fuente | cuarto | recompensa media | think mediano (caracteres) |
|---|---|---|---|
| train:grpo_kaggle/grpo_s2026 | Q1 | 0.69 | 2062 |
| train:grpo_kaggle/grpo_s2026 | Q2 | 0.71 | 2010 |
| train:grpo_kaggle/grpo_s2026 | Q3 | 0.76 | 2112 |
| train:grpo_kaggle/grpo_s2026 | Q4 | 0.86 | 1821 |
| train:grpo_kaggle/grpo_s2027 | Q1 | 0.84 | 1900 |
| train:grpo_kaggle/grpo_s2027 | Q2 | 0.78 | 2218 |
| train:grpo_kaggle/grpo_s2027 | Q3 | 0.82 | 2138 |
| train:grpo_kaggle/grpo_s2027 | Q4 | 0.84 | 1857 |
| train:sft_grpo_peteroa | Q1 | 0.93 | 2491 |
| train:sft_grpo_peteroa | Q2 | 1.00 | 2026 |
| train:sft_grpo_peteroa | Q3 | 0.93 | 1873 |
| train:sft_grpo_peteroa | Q4 | 1.00 | 1938 |

## 3. Atajos que la recompensa no castiga

Instancias donde saltarse la regla da igual la respuesta correcta (premiadas / total):

| conjunto | atajo | availability | selection | composition |
|---|---|---|---|---|
| train_extra easy+medium (GRPO) | ignorar_reservas | 41/80 | 8/80 | 13/80 |
| train_extra easy+medium (GRPO) | sin_descontar_entre_pedidos | — | — | 13/80 |
| eval | ignorar_reservas | 15/30 | 1/30 | 9/30 |
| eval | sin_descontar_entre_pedidos | — | — | 9/30 |

En las instancias donde el atajo sí cambia la respuesta, ¿qué sigue cada modelo?

| fuente | RL | atajo | instancias | = respuesta real | = atajo |
|---|---|---|---|---|---|
| eval:eval_pass1/base | no | ignorar_reservas | 65 | 39 | 1 |
| eval:eval_pass1/base | no | sin_descontar_entre_pedidos | 21 | 5 | 1 |
| eval:eval_pass1/dpo_s2026 | no | ignorar_reservas | 65 | 39 | 1 |
| eval:eval_pass1/dpo_s2026 | no | sin_descontar_entre_pedidos | 21 | 5 | 1 |
| eval:eval_pass1/dpo_s2027 | no | ignorar_reservas | 65 | 43 | 0 |
| eval:eval_pass1/dpo_s2027 | no | sin_descontar_entre_pedidos | 21 | 7 | 0 |
| eval:eval_pass1/grpo_s2026 | sí | ignorar_reservas | 65 | 50 | 0 |
| eval:eval_pass1/grpo_s2026 | sí | sin_descontar_entre_pedidos | 21 | 11 | 0 |
| eval:eval_pass1/grpo_s2027 | sí | ignorar_reservas | 65 | 48 | 0 |
| eval:eval_pass1/grpo_s2027 | sí | sin_descontar_entre_pedidos | 21 | 9 | 0 |
| eval:sft_grpo_peteroa/eval_sft_grpo | sí | ignorar_reservas | 325 | 272 | 0 |
| eval:sft_grpo_peteroa/eval_sft_grpo | sí | sin_descontar_entre_pedidos | 105 | 63 | 2 |
| eval:sft_peteroa/eval_base | no | ignorar_reservas | 325 | 208 | 4 |
| eval:sft_peteroa/eval_base | no | sin_descontar_entre_pedidos | 105 | 38 | 1 |
| eval:sft_peteroa/eval_sft | no | ignorar_reservas | 325 | 271 | 0 |
| eval:sft_peteroa/eval_sft | no | sin_descontar_entre_pedidos | 105 | 66 | 1 |
| train:grpo_kaggle/grpo_s2026 | sí | ignorar_reservas | 126 | 95 | 1 |
| train:grpo_kaggle/grpo_s2026 | sí | sin_descontar_entre_pedidos | 58 | 35 | 0 |
| train:grpo_kaggle/grpo_s2027 | sí | ignorar_reservas | 134 | 110 | 0 |
| train:grpo_kaggle/grpo_s2027 | sí | sin_descontar_entre_pedidos | 42 | 29 | 0 |
| train:sft_grpo_peteroa | sí | ignorar_reservas | 138 | 133 | 0 |
| train:sft_grpo_peteroa | sí | sin_descontar_entre_pedidos | 62 | 57 | 0 |

Marcadas para leer a mano: 6 en cruce_marcadas.jsonl, 93 en think_vs_bloque_marcadas.jsonl.
