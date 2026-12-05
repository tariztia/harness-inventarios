"""--adapter con --backend vllm: el adaptador se funde con el base y se carga esa carpeta.

Sin GPU, torch ni vllm: la fusion y el motor se reemplazan por dobles. La fusion real se
prueba aparte (ver la PR) porque necesita torch y peft.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from inventory_harness import backends

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import run_pilot  # noqa: E402


def make_adapter(folder: Path, weights: bytes = b"pesos") -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "adapter_config.json").write_text('{"r": 16}', encoding="utf-8")
    (folder / "adapter_model.safetensors").write_bytes(weights)
    return folder


def test_la_huella_cambia_con_los_pesos(tmp_path):
    one = make_adapter(tmp_path / "a")
    two = make_adapter(tmp_path / "b", b"otros pesos")
    assert backends.adapter_digest(one) == backends.adapter_digest(tmp_path / "a")
    assert backends.adapter_digest(one) != backends.adapter_digest(two)


def test_una_carpeta_sin_pesos_no_es_un_adaptador(tmp_path):
    (tmp_path / "adapter_config.json").write_text("{}", encoding="utf-8")
    with pytest.raises(FileNotFoundError, match="adapter_model.safetensors"):
        backends.adapter_digest(tmp_path)


def test_una_fusion_registrada_se_reutiliza_sin_cargar_modelos(tmp_path):
    adapter = make_adapter(tmp_path / "adapter")
    out = tmp_path / "fundido"
    out.mkdir()
    origin = {"model_id": "Qwen/Qwen3-1.7B", "adapter_sha256": backends.adapter_digest(adapter), "dtype": "auto"}
    (out / "merged_from.json").write_text(json.dumps(origin), encoding="utf-8")
    # Sin torch ni peft instalados: si intentara fundir, fallaria al importar.
    assert backends.merge_adapter("Qwen/Qwen3-1.7B", adapter, out) == str(out)


def test_vllm_carga_el_modelo_fundido_y_no_el_base(tmp_path, monkeypatch):
    adapter = make_adapter(tmp_path / "runs" / "dpo_s2026" / "adapter")
    monkeypatch.setenv("MERGED_DIR", str(tmp_path / "fundidos"))
    merges, engines = [], []

    def fake_merge(model_id, adapter_path, out_dir, torch_dtype="auto"):
        merges.append((model_id, Path(adapter_path), Path(out_dir)))
        return str(out_dir)

    def fake_engine(model_id, **options):
        engines.append((model_id, options))
        return SimpleNamespace(model_id=model_id)

    monkeypatch.setattr(backends, "merge_adapter", fake_merge)
    monkeypatch.setattr(backends, "VLLMBackend", fake_engine)
    monkeypatch.setattr(run_pilot, "choose_dtype", lambda model: "float16")
    monkeypatch.setattr(run_pilot, "vllm_dtype", lambda model: "float16")
    variants, _ = run_pilot.expand_variants(["Qwen/Qwen3-1.7B"], "on", adapter=str(adapter))
    run_pilot.make_backend(variants[0], False, [], "vllm", {"tensor_parallel_size": 1})
    expected = tmp_path / "fundidos" / (backends.adapter_digest(adapter)[:16] + "_float16")
    assert merges == [("Qwen/Qwen3-1.7B", adapter, expected)]
    assert engines[0][0] == str(expected)
    assert engines[0][1]["name"] == "Qwen/Qwen3-1.7B+think+lora:dpo_s2026"


def test_vllm_sin_adaptador_no_funde(monkeypatch):
    monkeypatch.setattr(backends, "merge_adapter", lambda *a, **k: pytest.fail("no debia fundir"))
    monkeypatch.setattr(backends, "VLLMBackend", lambda model_id, **options: model_id)
    monkeypatch.setattr(run_pilot, "vllm_dtype", lambda model: "float16")
    variants, _ = run_pilot.expand_variants(["Qwen/Qwen3-1.7B"], "on")
    assert run_pilot.make_backend(variants[0], False, [], "vllm", {"tensor_parallel_size": 1}) == "Qwen/Qwen3-1.7B"


def gen_config(adapter, backend):
    args = run_pilot.parse_args(["--stage", "eval_final", "--backend", backend, "--adapter", str(adapter),
                                 "--models", "Qwen/Qwen3-1.7B", "--out", "x"])
    variants, _ = run_pilot.expand_variants(["Qwen/Qwen3-1.7B"], "on", adapter=str(adapter))
    return run_pilot.build_gen_config(args, variants[0], 8)


def test_con_vllm_la_configuracion_lleva_la_huella_del_adaptador(tmp_path):
    one = make_adapter(tmp_path / "s1" / "adapter")
    two = make_adapter(tmp_path / "s2" / "adapter", b"otros pesos")
    assert gen_config(one, "vllm")["adapter_sha256"] == backends.adapter_digest(one)
    # Dos adaptadores distintos no se pueden reanudar en la misma carpeta.
    assert run_pilot.comparable_config(gen_config(one, "vllm")) != run_pilot.comparable_config(gen_config(two, "vllm"))
    # Con HF no cambia nada: las carpetas anteriores se siguen reanudando.
    assert "adapter_sha256" not in gen_config(one, "hf")


# --- DPO sobre el SFT: --init-adapter ------------------------------------------------


def test_la_carpeta_fundida_de_un_dpo_depende_tambien_del_sft(tmp_path, monkeypatch):
    monkeypatch.setenv("MERGED_DIR", str(tmp_path))
    sft = make_adapter(tmp_path / "sft" / "adapter")
    dpo = make_adapter(tmp_path / "dpo" / "adapter", b"dpo")
    other_sft = make_adapter(tmp_path / "sft2" / "adapter", b"otro sft")
    assert backends.merged_model_dir(sft) == tmp_path / backends.adapter_digest(sft)[:16]
    assert backends.merged_model_dir(dpo, on=sft) != backends.merged_model_dir(dpo, on=other_sft)
    assert backends.merged_model_dir(dpo, on=sft) != backends.merged_model_dir(dpo)
    assert backends.merged_model_dir(sft, dtype="torch.bfloat16").name.endswith("_bfloat16")
    assert backends.merged_model_dir(sft, dtype="auto") == backends.merged_model_dir(sft)


def test_la_etiqueta_lleva_los_dos_adaptadores_en_orden():
    variants, _ = run_pilot.expand_variants(
        ["Qwen/Qwen3-1.7B"], "on", adapter="runs/dpo_sobre_sft/adapter", init_adapter="runs/sft/adapter")
    assert variants[0]["label"] == "Qwen/Qwen3-1.7B+think+lora:sft+lora:dpo_sobre_sft"
    with pytest.raises(ValueError):
        run_pilot.expand_variants(["Qwen/Qwen3-1.7B"], "on", init_adapter="runs/sft/adapter")


def test_init_adapter_sin_adapter_se_rechaza(tmp_path):
    with pytest.raises(SystemExit):
        run_pilot.main(["--stage", "eval_final", "--models", "Qwen/Qwen3-1.7B", "--dry-run",
                        "--init-adapter", str(tmp_path / "sft"), "--out", str(tmp_path / "salida")])


@pytest.fixture
def fake_engines(monkeypatch, tmp_path):
    monkeypatch.setenv("MERGED_DIR", str(tmp_path / "fundidos"))
    calls = {"merges": [], "vllm": [], "hf": []}

    def fake_merge(model_id, adapter_path, out_dir, torch_dtype="auto"):
        calls["merges"].append((str(model_id), Path(adapter_path), Path(out_dir)))
        return str(out_dir)

    monkeypatch.setattr(backends, "merge_adapter", fake_merge)
    monkeypatch.setattr(backends, "VLLMBackend", lambda model_id, **o: calls["vllm"].append(model_id))
    monkeypatch.setattr(backends, "HFBackend", lambda model_id, **o: calls["hf"].append((model_id, o["adapter"])))
    monkeypatch.setattr(run_pilot, "choose_dtype", lambda model: "float16")
    monkeypatch.setattr(run_pilot, "vllm_dtype", lambda model: "float16")
    monkeypatch.setattr(run_pilot, "quantization_kwargs", lambda model: {})
    return calls


def stacked_variant(tmp_path):
    sft = make_adapter(tmp_path / "sft" / "adapter")
    dpo = make_adapter(tmp_path / "dpo" / "adapter", b"dpo")
    variants, _ = run_pilot.expand_variants(["Qwen/Qwen3-1.7B"], "on", adapter=str(dpo), init_adapter=str(sft))
    return variants[0], sft, dpo


def test_con_vllm_el_dpo_se_funde_sobre_el_sft_fundido(tmp_path, fake_engines):
    variant, sft, dpo = stacked_variant(tmp_path)
    run_pilot.make_backend(variant, False, [], "vllm", {"tensor_parallel_size": 1})
    sft_dir = backends.merged_model_dir(sft, dtype="float16")
    dpo_dir = backends.merged_model_dir(dpo, on=sft, dtype="float16")
    assert fake_engines["merges"] == [("Qwen/Qwen3-1.7B", sft, sft_dir), (str(sft_dir), dpo, dpo_dir)]
    assert fake_engines["vllm"] == [str(dpo_dir)]


def test_con_hf_el_dpo_se_aplica_sobre_el_sft_fundido(tmp_path, fake_engines):
    variant, sft, dpo = stacked_variant(tmp_path)
    run_pilot.make_backend(variant, False, [], "hf")
    assert fake_engines["hf"] == [(str(backends.merged_model_dir(sft, dtype="float16")), str(dpo))]
    assert len(fake_engines["merges"]) == 1


def test_la_configuracion_lleva_la_huella_del_sft_con_cualquier_backend(tmp_path):
    variant, sft, dpo = stacked_variant(tmp_path)
    for backend in ("hf", "vllm"):
        args = run_pilot.parse_args(["--stage", "eval_final", "--backend", backend, "--adapter", str(dpo),
                                     "--init-adapter", str(sft), "--models", "Qwen/Qwen3-1.7B", "--out", "x"])
        assert run_pilot.build_gen_config(args, variant, 8)["init_adapter_sha256"] == backends.adapter_digest(sft)


def test_train_dpo_acepta_un_adaptador_inicial():
    import train_dpo

    assert train_dpo.parse_args(["--out", "x", "--init-adapter", "runs/sft/adapter"]).init_adapter == Path("runs/sft/adapter")
    assert train_dpo.parse_args(["--out", "x"]).init_adapter is None


# --- Particion test ------------------------------------------------------------------

# Huella de las 90 instancias de test_final. Si cambia, cambio el generador o la etapa, y
# test deja de ser la misma particion reservada que se reporta.
TEST_FINAL_FINGERPRINT = "9a1f58b7845a54c6fd7e2b6ec4a04f8d9fbdb122e67657a9f4750820cb7330b9"


def test_test_final_mide_90_instancias_de_test_fijas_y_ajenas_a_eval():
    from inventory_harness.generator import fingerprint

    stage = run_pilot.STAGES["test_final"]
    assert {k: stage[k] for k in ("split", "n_per_cell", "base_seed", "n_samples")} == {
        "split": "test", "n_per_cell": 10, "base_seed": 2026, "n_samples": 5}
    instances = run_pilot.build_dataset(stage["split"], stage["n_per_cell"], stage["base_seed"])
    assert len(instances) == 90 and {i.split for i in instances} == {"test"}
    assert run_pilot.dataset_fingerprint(instances) == TEST_FINAL_FINGERPRINT
    evaluation = run_pilot.build_dataset("eval", 10, 2026)
    assert not {fingerprint(i) for i in instances} & {fingerprint(i) for i in evaluation}


def test_test_final_en_seco_corre_las_dos_condiciones(tmp_path):
    out = tmp_path / "salida"
    assert run_pilot.main(["--stage", "test_final", "--models", "Qwen/Qwen3-1.7B", "--thinking", "on",
                           "--dry-run", "--limit", "2", "--n-samples", "1", "--out", str(out)]) == 0
    manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["dataset"]["split"] == "test" and manifest["dataset"]["fingerprint"] == TEST_FINAL_FINGERPRINT
