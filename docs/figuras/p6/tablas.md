# Tablas de la evaluación unificada (P6)

Generadas por `scripts/figuras_p6.py`. pass@1 insesgado en %: aciertos sobre las 5 muestras, promediado por instancia (90 instancias de `eval`, 30 por dificultad). IC95 normal sobre instancias. Para los caminos E+M, hard es un nivel no visto.

## Tabla 1a. Resultados en `tools`

| Camino | Entrenado con | Easy | Medium | Hard | Total | IC95 | Δ vs base (pp) | p | pass@5 | Fallos por tope de tokens |
|---|---|---|---|---|---|---|---|---|---|---|
| Base | — | 78,7 | 45,3 | 20,7 | 48,2 | 40,1–56,4 | — | — | 64/90 | 6/450 |
| SFT | visible E+M | 69,3 | 45,3 | 26,7 | 47,1 | 39,1–55,1 | -1,1 | 0,735 | 66/89 | 16/449 |
| SFT → GRPO | visible E+M | 75,3 | 45,3 | 28,0 | 49,6 | 41,0–58,1 | +1,3 | 0,702 | 64/90 | 23/450 |
| GRPO | visible E+M | 82,0 | 42,7 | 22,0 | 48,9 | 40,3–57,5 | +0,7 | 0,819 | 61/90 | 11/450 |
| SFT → DPO | visible E+M | 80,0 | 50,7 | 30,7 | 53,8 | 45,4–62,2 | +5,6 | 0,054 | 66/90 | 47/450 |
| SFT tools | tools E+M | 100,0 | 88,0 | 62,0 | 83,3 | 76,9–89,7 | +35,1 | < 0,001 | 82/90 | 11/450 |
| SFT tools → DPO | tools E+M | 100,0 | 92,0 | 60,0 | 84,0 | 77,5–90,5 | +35,8 | < 0,001 | 82/90 | 38/450 |
| SFT (todo) | visible E+M+H | 58,0 | 41,3 | 30,7 | 43,3 | 35,1–51,5 | -4,9 | 0,132 | 60/90 | 25/450 |
| SFT (todo) → GRPO M+H | visible E+M+H | 58,0 | 44,7 | 34,0 | 45,6 | 37,0–54,1 | -2,7 | 0,433 | 60/90 | 20/450 |

## Tabla 1b. Resultados en `visible`

| Camino | Entrenado con | Easy | Medium | Hard | Total | IC95 | Δ vs base (pp) | p | pass@5 | Fallos por tope de tokens |
|---|---|---|---|---|---|---|---|---|---|---|
| Base | — | 84,7 | 69,3 | 42,7 | 65,6 | 58,5–72,6 | — | — | 79/90 | 22/450 |
| SFT | visible E+M | 100,0 | 95,3 | 61,3 | 85,6 | 79,1–92,0 | +20,0 | < 0,001 | 82/90 | 2/450 |
| SFT → GRPO | visible E+M | 100,0 | 96,0 | 60,0 | 85,3 | 78,9–91,7 | +19,8 | < 0,001 | 82/90 | 2/450 |
| GRPO | visible E+M | 91,3 | 72,7 | 48,0 | 70,7 | 63,5–77,8 | +5,1 | 0,079 | 81/90 | 15/450 |
| SFT → DPO | visible E+M | 100,0 | 97,3 | 63,3 | 86,9 | 80,6–93,1 | +21,3 | < 0,001 | 82/90 | 5/450 |
| SFT tools | tools E+M | 100,0 | 94,7 | 66,7 | 87,1 | 81,0–93,2 | +21,6 | < 0,001 | 82/90 | 7/450 |
| SFT tools → DPO | tools E+M | 100,0 | 93,3 | 63,3 | 85,6 | 79,4–91,8 | +20,0 | < 0,001 | 82/90 | 16/450 |
| SFT (todo) | visible E+M+H | 100,0 | 97,3 | 77,3 | 91,6 | 86,9–96,2 | +26,0 | < 0,001 | 88/90 | 1/450 |
| SFT (todo) → GRPO M+H | visible E+M+H | 100,0 | 97,3 | 72,7 | 90,0 | 85,0–95,0 | +24,4 | < 0,001 | 87/90 | 3/450 |

## Tabla 2. Comparaciones pareadas por instancia (prueba exacta de cambio de signo, sin corrección por multiplicidad)

| Grupo | Comparación | Δ tools (pp) | IC95 tools | p tools | Δ visible (pp) | IC95 visible | p visible |
|---|---|---|---|---|---|---|---|
| Contra el base | SFT | -1,1 | -6,2 a +4,0 | 0,735 | +20,0 | +14,6 a +25,4 | < 0,001 |
| Contra el base | SFT → GRPO | +1,3 | -4,3 a +7,0 | 0,702 | +19,8 | +14,4 a +25,2 | < 0,001 |
| Contra el base | GRPO | +0,7 | -3,1 a +4,5 | 0,819 | +5,1 | -0,3 a +10,5 | 0,079 |
| Contra el base | SFT → DPO | +5,6 | +0,2 a +10,9 | 0,054 | +21,3 | +15,8 a +26,9 | < 0,001 |
| Contra el base | SFT tools | +35,1 | +28,5 a +41,8 | < 0,001 | +21,6 | +16,3 a +26,9 | < 0,001 |
| Ablación | Trazas tools en vez de visible (SFT tools − SFT) | +36,2 | +29,6 a +42,9 | < 0,001 | +1,6 | -1,1 a +4,2 | 0,332 |
| Ablación | Hard en el SFT (SFT (todo) − SFT) | -3,8 | -8,7 a +1,1 | 0,156 | +6,0 | +1,8 a +10,2 | 0,006 |
| Ablación | GRPO sobre el SFT (SFT → GRPO − SFT) | +2,4 | -1,7 a +6,6 | 0,303 | -0,2 | -2,8 a +2,4 | 1,000 |
| Ablación | GRPO M+H sobre SFT (todo) | +2,2 | -2,3 a +6,8 | 0,391 | -1,6 | -3,6 a +0,5 | 0,213 |
| Ablación | DPO sobre el SFT (SFT → DPO − SFT) | +6,7 | +2,9 a +10,4 | 0,001 | +1,3 | -1,0 a +3,7 | 0,368 |
| Ablación | DPO sobre SFT tools | +0,7 | -2,6 a +4,0 | 0,794 | -1,6 | -4,1 a +1,0 | 0,322 |

## Tabla 3. Presupuesto: minutos de entrenamiento (`train_runtime`), sin contar la evaluación

| Camino | Etapas (min de H100) | Total (min) | Dentro del tope de 70 min |
|---|---|---|---|
| SFT | 13,6 | 13,6 | Sí |
| SFT → GRPO | 13,6 + 47,7 | 61,3 | Sí |
| GRPO | 61,8 | 61,8 | Sí |
| SFT → DPO | 13,6 + 2,2 | 15,8 | Sí |
| SFT tools | 15,1 | 15,1 | Sí |
| SFT tools → DPO | 15,1 + 4,3 | 19,4 | Sí |
| SFT (todo) | 21,4 | 21,4 | Sí |
| SFT (todo) → GRPO M+H | 21,4 + 65,2 | 86,6 | No (+16,6) |

## Tabla 4. Uso de la herramienta en `tools` (% de las 450 respuestas)

| Camino | Llamada válida | Pidió los datos necesarios | Excede 2 rondas | Observación falsificada | Llamadas por respuesta | Tokens por respuesta |
|---|---|---|---|---|---|---|
| Base | 95,6 | 73,8 | 11,1 | 0,0 | 3,4 | 1793 |
| SFT | 78,4 | 70,6 | 24,7 | 0,0 | 4,1 | 2268 |
| SFT → GRPO | 77,8 | 67,8 | 21,6 | 0,0 | 4,0 | 2255 |
| GRPO | 94,2 | 72,4 | 12,0 | 0,0 | 3,3 | 1868 |
| SFT → DPO | 76,7 | 71,8 | 18,4 | 0,0 | 4,3 | 2674 |
| SFT tools | 97,6 | 95,3 | 0,0 | 0,0 | 2,2 | 1791 |
| SFT tools → DPO | 92,0 | 90,7 | 0,0 | 0,0 | 2,0 | 2055 |
| SFT (todo) | 83,3 | 78,7 | 34,2 | 0,0 | 5,7 | 2520 |
| SFT (todo) → GRPO M+H | 84,9 | 78,4 | 36,2 | 0,0 | 5,4 | 2390 |

## Tabla 5. Entrenamiento de GRPO (45 pasos, 8 respuestas por prompt)

| Camino | Grupos sin señal (%) | Recompensa, primeros 10 pasos | Recompensa, últimos 10 pasos |
|---|---|---|---|
| GRPO | 43 | 65 | 83 |
| SFT → GRPO | 82 | 96 | 98 |
| SFT (todo) → GRPO M+H | 61 | 72 | 81 |

## Tabla 6. Auditoría de aciertos: genuinos sobre 50 aciertos por camino (primera lectura de Claude; la cifra del paper es la de la revisión humana, `results/auditoria_manual/`)

| Camino | tools | visible | Total | IC95 (Wilson) |
|---|---|---|---|---|
| Base | 21/25 | 23/25 | 44/50 | 76–94 % |
| SFT | 24/24 | 24/26 | 48/50 | 87–99 % |
| SFT → GRPO | 24/24 | 23/26 | 47/50 | 84–98 % |
| GRPO | 24/25 | 25/25 | 49/50 | 90–100 % |
| SFT → DPO | 24/24 | 23/26 | 47/50 | 84–98 % |
| SFT tools | 24/26 | 21/24 | 45/50 | 79–96 % |
| SFT tools → DPO | 27/27 | 20/23 | 47/50 | 84–98 % |
| SFT (todo) | 23/23 | 27/27 | 50/50 | 93–100 % |
| SFT (todo) → GRPO M+H | 23/24 | 26/26 | 49/50 | 90–100 % |
| Todos |  |  | 426/450 | 92–96 % |

