# Datos del SFT mixto (`visible` + `tools`, tres niveles)

`sft.jsonl` junta, sin cambios, dos conjuntos que ya están en el repo:

| Origen | Condición | easy | medium | hard | Total |
|---|---|---:|---:|---:|---:|
| `results/datos_combinados/sft.jsonl` | `visible` | 836 | 830 | 696 | 2.362 |
| `results/datos_tools_nativo/sft.jsonl` | `tools` (formato nativo) | 388 | 386 | 302 | 1.076 |
| **Total** | | | | | **3.438** |

Las trazas `visible` son las del SFT (todo). Las de `tools` son las del SFT `tools`, más hard. De `datos_combinados` se toman solo las `visible`, porque sus trazas `tools` son del formato anterior.

No se sube el archivo porque repite esas trazas. Se regenera con:

```bash
python - <<'PY'
import json
with open("results/datos_sft_mixto/sft.jsonl", "w", encoding="utf-8", newline="\n") as out:
    for path, cond in [("results/datos_combinados/sft.jsonl", "visible"),
                       ("results/datos_tools_nativo/sft.jsonl", "tools")]:
        for line in open(path, encoding="utf-8"):
            row = json.loads(line)
            if row["condition"] == cond:
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
PY
```

md5 esperado: `2802bad6a6987b0901b478ebc487b261`, el mismo del archivo usado en Peteroa (trabajo 12561, [`p9_sft_mixto.sbatch`](../peteroa_e3/slurm/p9_sft_mixto.sbatch)).
