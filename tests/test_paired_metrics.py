"""pass@k insesgado, fallos por truncamiento y pruebas pareadas, con valores calculados a mano."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import pytest

from inventory_harness.metrics import (
    group_instances,
    mcnemar_exact,
    paired_comparison,
    sign_flip_exact,
    summarize_rows,
    unbiased_pass_at_k,
    unbiased_pass_at_k_instance,
)
from test_metrics import grid, row

ROOT = Path(__file__).resolve().parents[1]


# --- Estimador insesgado ---------------------------------------------------


@pytest.mark.parametrize(
    "n,c,k,expected",
    [
        (5, 0, 1, 0.0),
        (5, 2, 1, 0.4),  # k = 1: c / n
        (5, 5, 1, 1.0),
        (5, 1, 5, 1.0),  # con k = n, basta un acierto
        (5, 0, 5, 0.0),
        (5, 2, 2, 1 - math.comb(3, 2) / math.comb(5, 2)),  # 1 - 3/10 = 0.7
        (5, 4, 2, 1.0),  # n - c < k
    ],
)
def test_unbiased_instance(n, c, k, expected):
    assert unbiased_pass_at_k_instance(n, c, k) == pytest.approx(expected)


def test_unbiased_rejects_impossible_values():
    with pytest.raises(ValueError):
        unbiased_pass_at_k_instance(3, 1, 5)
    with pytest.raises(ValueError):
        unbiased_pass_at_k_instance(5, 6, 1)


def test_unbiased_pass1_uses_every_sample_not_only_the_first():
    # A acierta solo en la muestra 0; B acierta en todas menos la 0.
    instances = group_instances(grid({"A": [1, 0, 0, 0, 0], "B": [0, 1, 1, 1, 1]}))
    result = unbiased_pass_at_k(instances, 1)
    assert result["tasa"] == pytest.approx((0.2 + 0.8) / 2)
    assert result["aciertos_esperados"] == pytest.approx(1.0)
    assert result["n"] == 2
    low, high = result["ic95"]
    assert 0.0 <= low < 0.5 < high <= 1.0


def test_unbiased_interval_without_variance_falls_back_to_wilson():
    instances = group_instances(grid({f"I{i}": [1] * 5 for i in range(10)}))
    low, high = unbiased_pass_at_k(instances, 1)["ic95"]
    assert high == 1.0
    assert low == pytest.approx(0.7225, abs=1e-4)  # Wilson 10/10


def test_unbiased_leaves_out_instances_with_fewer_than_k_samples():
    instances = group_instances(grid({"A": [1, 1, 1, 1, 1], "B": [0, 0]}))
    assert unbiased_pass_at_k(instances, 5)["n"] == 1
    assert unbiased_pass_at_k(instances, 1)["n"] == 2


def test_summary_includes_unbiased_and_failure_split():
    rows = grid({"A": [1, 0, 0], "B": [0, 0, 1]})
    rows[1].update(usage={"new_tokens": 512, "stop_reasons": ["length"]}, gen_config={"max_new_tokens": 512})
    summary = summarize_rows(rows, ks=(1,))
    assert summary["pass@1_insesgado"]["tasa"] == pytest.approx(1 / 3)
    assert summary["pass@1"]["aciertos"] == 1  # muestra 0: solo A
    assert summary["fallos"] == {"n": 4, "por_tope_de_tokens": 1, "otros": 3, "muestras": 6}


def test_a_truncated_success_is_not_counted_as_a_truncated_failure():
    rows = [row("A", 0, 1.0)]
    rows[0].update(usage={"new_tokens": 512, "stop_reasons": ["length"]}, gen_config={"max_new_tokens": 512})
    assert summarize_rows(rows, ks=(1,))["fallos"]["por_tope_de_tokens"] == 0


# --- Pruebas exactas -------------------------------------------------------


def test_mcnemar_known_values():
    assert mcnemar_exact(0, 0) == 1.0
    assert mcnemar_exact(16, 4) == pytest.approx(0.01182, abs=1e-5)  # SFT frente al base (E2)
    assert mcnemar_exact(5, 0) == pytest.approx(2 / 32)
    assert mcnemar_exact(3, 4) == 1.0


def test_sign_flip_by_enumeration():
    assert sign_flip_exact([]) == 1.0
    assert sign_flip_exact([0, 0]) == 1.0
    assert sign_flip_exact([1, 1, 1, 1, 1]) == pytest.approx(2 / 32)
    # Sumas posibles de ±5 ±1 ±2: 8, 6, 4, 2, -2, -4, -6, -8. |S| >= 6 en 4 de 8.
    assert sign_flip_exact([5, -1, 2]) == pytest.approx(0.5)
    assert sign_flip_exact([-3, 0, -3]) == pytest.approx(0.5)


def test_sign_flip_matches_brute_force():
    import itertools

    values = [3, -1, 2, 2, -5, 1, 4]
    observed = abs(sum(values))
    hits = sum(
        abs(sum(s * abs(v) for s, v in zip(signs, values))) >= observed
        for signs in itertools.product((1, -1), repeat=len(values))
    )
    assert sign_flip_exact(values) == pytest.approx(hits / 2 ** len(values))


# --- Comparacion pareada ---------------------------------------------------


def instances_of(pattern):
    return {unit[2]: samples for unit, samples in group_instances(grid(pattern)).items()}


def test_paired_comparison_counts():
    ref = instances_of({"A": [0, 0, 0, 0, 0], "B": [1, 1, 1, 1, 1], "C": [0, 1, 0, 0, 0], "D": [1, 0, 0, 0, 0]})
    new = instances_of({"A": [1, 1, 1, 1, 0], "B": [1, 1, 1, 1, 1], "C": [0, 0, 0, 0, 0], "E": [1, 1, 1, 1, 1]})
    result = paired_comparison(ref, new, k=5)
    assert result["instancias"] == 3  # A, B y C; D y E no tienen par
    assert result["sin_par"] == 2
    u = result["pass@1_insesgado"]
    assert u["referencia"] == pytest.approx((0 + 1 + 0.2) / 3)
    assert u["otro"] == pytest.approx((0.8 + 1 + 0) / 3)
    assert u["diferencia"] == pytest.approx((0.8 - 0.2) / 3)
    assert (u["mejora"], u["empeora"]) == (1, 1)
    # Diferencias enteras: A 4·5 - 0·5 = 20, C 0·5 - 1·5 = -5. Sumas posibles ±20 ±5: 25, 15,
    # -15, -25; todas con |S| >= 15, asi que p = 1.
    assert u["p_cambio_de_signo"] == pytest.approx(1.0)
    m0 = result["pass@1_muestra0"]
    assert (m0["referencia"], m0["otro"], m0["gana"], m0["pierde"]) == (1, 2, 1, 0)
    m5 = result["pass@5"]
    assert (m5["referencia"], m5["otro"], m5["gana"], m5["pierde"]) == (2, 2, 1, 1)


def test_paired_comparison_with_itself_is_null():
    ref = instances_of({"A": [1, 0, 1, 0, 1], "B": [0, 0, 0, 0, 1]})
    result = paired_comparison(ref, ref, k=5)
    assert result["pass@1_insesgado"]["diferencia"] == 0
    assert result["pass@1_insesgado"]["p_cambio_de_signo"] == 1.0
    assert result["pass@1_muestra0"]["p_mcnemar"] == 1.0


# --- Script ----------------------------------------------------------------


def write_folder(folder: Path, model: str, pattern: dict[str, list[int]]) -> None:
    folder.mkdir(parents=True)
    rows = grid(pattern)
    for r in rows:
        r["model"] = model
        r["difficulty"] = "hard" if r["instance_id"].startswith("H") else "easy"
    (folder / f"rollouts_{model}.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")


def test_compare_models_script(tmp_path):
    sys.path.insert(0, str(ROOT / "scripts"))
    import compare_models

    write_folder(tmp_path / "base", "base", {"E1": [1, 1, 0, 0, 0], "H1": [0, 0, 0, 0, 0]})
    write_folder(tmp_path / "sft", "sft", {"E1": [1, 1, 1, 1, 1], "H1": [0, 1, 0, 0, 0]})
    out = tmp_path / "comparacion.md"
    assert compare_models.main([str(tmp_path / "base"), str(tmp_path / "sft"), "--labels", "base", "sft", "--out", str(out)]) == 0
    text = out.read_text(encoding="utf-8")
    assert "## Condición `tools`" in text
    data = json.loads(out.with_suffix(".json").read_text(encoding="utf-8"))
    sft = data["modelos"][1]["condiciones"]["tools"]
    assert sft["total"]["pass@1_insesgado"]["diferencia"] == pytest.approx(((1 - 0.4) + (0.2 - 0)) / 2)
    assert sft["hard"]["instancias"] == 1


def test_compare_models_refuses_a_folder_with_two_models(tmp_path):
    sys.path.insert(0, str(ROOT / "scripts"))
    import compare_models

    write_folder(tmp_path / "a", "m1", {"E1": [1]})
    extra = grid({"E1": [0]})
    extra[0]["model"] = "m2"
    with (tmp_path / "a" / "rollouts_m1.jsonl").open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(extra[0]) + "\n")
    with pytest.raises(SystemExit):
        compare_models.load_folder(tmp_path / "a")
    model, rows = compare_models.load_folder(tmp_path / "a", model_filter="m2")
    assert model == "m2" and len(rows) == 1
