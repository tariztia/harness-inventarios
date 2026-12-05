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
    origin = {"model_id": "Qwen/Qwen3-1.7B", "adapter_sha256": backends.adapter_digest(adapter)}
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
    expected = tmp_path / "fundidos" / backends.adapter_digest(adapter)[:16]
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
