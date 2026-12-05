"""DPO con LoRA sobre los pares (correcta, incorrecta) del profesor (camino 5 del proyecto).

Uso (humo):
    python scripts/train_dpo.py --out runs/dpo_humo --limit 6 --max-steps 2
DPO completo sobre los 106 pares:
    python scripts/train_dpo.py --out runs/dpo
Solo con pares sin herramientas (una sola ronda por respuesta):
    python scripts/train_dpo.py --out runs/dpo_visible --condition visible
DPO despues del SFT (la receta del plan): el adaptador del SFT se funde con el base y el DPO
entrena un LoRA nuevo sobre ese modelo, que tambien es la referencia:
    python scripts/train_dpo.py --out runs/dpo_sobre_sft --init-adapter runs/sft/adapter
Para evaluarlo: run_pilot.py --init-adapter runs/sft/adapter --adapter runs/dpo_sobre_sft/adapter.
Solo con pares con herramienta (los resultados quedan fuera de la perdida):
    python scripts/train_dpo.py --out runs/dpo_tools --condition tools --data <dpo.jsonl de K3 + K4>

Usa el DPOTrainer de TRL. El modelo de referencia es el mismo modelo sin el adaptador, asi
que no hace falta cargar una segunda copia.

Pares con herramientas. `chosen` y `rejected` alternan mensajes del asistente con resultados
de la herramienta (mensajes `tool`). El DPOTrainer de TRL 1.18.2 calcula la perdida sobre todo
lo que sigue al prompt, resultados incluidos, y no tiene como excluir partes. Si hay pares
`tools`, este script los tokeniza el mismo (`training_prep.dpo_tokenize`, con el esquema de la
herramienta como al generar) y usa un collator que multiplica la `completion_mask` de TRL por
una mascara con 1 solo en los mensajes del asistente. Los resultados quedan en el contexto
pero no suman log-probabilidad, ni en el modelo ni en la referencia. Sin pares `tools` el
camino es el de siempre: el formato conversacional de TRL, sin cambios.

Los pares que no caben en --max-length se descartan con --drop-longer en vez de truncarse:
truncar puede cortar justo el `<answer>` de ambas respuestas y dejar un par sin senal.

Salida en --out: `adapter/`, `train_log.json`, `log.jsonl` (lo mismo, pero se escribe paso a
paso: sirve si la corrida se corta) y `manifest.json`.

Con --max-minutes el entrenamiento se detiene solo al cumplirse el tiempo y guarda el adaptador
y los registros como si hubiera terminado: sirve para acotar una corrida en Kaggle.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import train_common as common  # noqa: E402
from inventory_harness import training_prep as prep  # noqa: E402


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    common.add_common_args(parser, lr=2e-5, epochs=3)
    parser.add_argument("--data", type=Path, default=common.DEFAULT_DPO, help="dpo.jsonl")
    parser.add_argument("--condition", choices=("all", "visible", "tools"), default="all")
    parser.add_argument("--beta", type=float, default=0.1, help="fuerza de la restriccion al modelo de referencia")
    parser.add_argument("--loss-type", default="sigmoid",
                        help="perdida de TRL (sigmoid = DPO original, ipo, hinge...). Se fija explicito para no "
                        "depender del valor por omision de TRL; sigmoid es el que usaban todas las corridas anteriores")
    parser.add_argument("--max-length", type=int, default=4096, help="tokens de prompt mas respuesta")
    parser.add_argument("--drop-longer", action="store_true",
                        help="descarta los pares con algun lado mas largo que --max-length en vez de truncarlos")
    parser.add_argument("--init-adapter", type=Path,
                        help="adaptador de partida (por ejemplo el del SFT): se funde con --model y el DPO "
                        "entrena un LoRA nuevo encima; la referencia es ese modelo fundido")
    parser.add_argument("--max-minutes", type=float,
                        help="detiene el entrenamiento tras N minutos de entrenar (sin contar la carga del modelo) y guarda lo hecho")
    return parser.parse_args(argv)


def longest_side(tokenizer, example: dict) -> int:
    """Tokens de prompt mas respuesta del lado mas largo del par, con la plantilla de chat."""
    sizes = []
    for side in ("chosen", "rejected"):
        ids = tokenizer.apply_chat_template(example["prompt"] + example[side], tokenize=True)
        if isinstance(ids, dict) or hasattr(ids, "keys"):
            ids = ids["input_ids"]
        sizes.append(len(ids))
    return max(sizes)


def pair_length(example: dict) -> int:
    """Tokens de prompt mas respuesta del lado mas largo de un par ya tokenizado."""
    return len(example["prompt_ids"]) + max(len(example["chosen_ids"]), len(example["rejected_ids"]))


def masked_classes():
    """Collator y trainer que dejan los mensajes `tool` fuera de la perdida (ver el docstring)."""
    import torch
    from trl import DPOTrainer
    from trl.trainer.dpo_trainer import DataCollatorForPreference

    class ToolMaskedCollator(DataCollatorForPreference):
        def torch_call(self, examples):
            output = super().torch_call(examples)
            rows = prep.loss_mask_rows(examples, self.max_length, self.truncation_mode)
            mask = torch.zeros_like(output["completion_mask"])
            for index, row in enumerate(rows):
                mask[index, : len(row)] = torch.tensor(row, dtype=mask.dtype)
            output["completion_mask"] = output["completion_mask"] * mask
            return output

    class ToolMaskedDPOTrainer(DPOTrainer):
        def _prepare_dataset(self, dataset, processing_class, args, dataset_name):
            return dataset  # ya viene tokenizado por dpo_tokenize

        def _set_signature_columns_if_needed(self):
            super()._set_signature_columns_if_needed()
            for column in ("chosen_loss_mask", "rejected_loss_mask"):
                if column not in self._signature_columns:
                    self._signature_columns.append(column)

    return ToolMaskedCollator, ToolMaskedDPOTrainer


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    from datasets import Dataset
    from transformers import TrainerCallback, set_seed
    from trl import DPOConfig, DPOTrainer

    set_seed(args.seed)
    rows = prep.load_jsonl(args.data)
    rows = prep.keep_conditions(prep.keep_difficulties(rows, args.difficulties), args.condition)
    if args.limit:
        rows = rows[: args.limit]
    if not rows:
        raise SystemExit("No quedaron pares. Revisa --data, --condition y --difficulties.")
    model_path = args.model
    if args.init_adapter:
        # Con el SFT fundido, la referencia del DPO (el modelo sin el LoRA nuevo) es el SFT y
        # no el base. Si se cargara el adaptador del SFT como entrenable, la referencia
        # quedaria en el base y el DPO ademas moveria los pesos del SFT.
        from inventory_harness.backends import adapter_digest, merge_adapter, merged_model_dir

        dtype = common.model_dtype()
        model_path = merge_adapter(args.model, args.init_adapter, merged_model_dir(args.init_adapter, dtype=dtype),
                                   torch_dtype=dtype)
        print(f"Adaptador inicial fundido en {model_path}", flush=True)
    tokenizer = common.load_tokenizer(model_path)
    # Con un solo par `tools`, todos van por el camino con mascara (en uno visible la mascara
    # cubre toda la respuesta, igual que TRL).
    masked = any(prep.has_tool_messages(row) for row in rows)
    if masked:
        examples = [prep.dpo_tokenize(tokenizer, row) for row in rows]
        length = pair_length
    else:
        examples = [prep.dpo_example(row) for row in rows]
        length = lambda example: longest_side(tokenizer, example)  # noqa: E731
    stats = {"pares": len(examples), "mascara_tool": masked}
    if args.drop_longer:
        kept = [ex for ex in examples if length(ex) <= args.max_length]
        stats["descartados_por_largo"] = len(examples) - len(kept)
        examples = kept
        stats["pares"] = len(examples)
    if not examples:
        raise SystemExit("Todos los pares superan --max-length.")
    dataset = Dataset.from_list(examples)
    print(f"DPO: {stats}", flush=True)

    model = common.load_model(model_path)
    config = DPOConfig(
        output_dir=str(args.out / "trainer"),
        num_train_epochs=args.epochs,
        max_steps=args.max_steps,
        per_device_train_batch_size=args.batch_size,
        gradient_accumulation_steps=args.grad_accum,
        learning_rate=args.learning_rate,
        beta=args.beta,
        loss_type=[args.loss_type],
        max_length=args.max_length,
        logging_steps=args.logging_steps,
        save_strategy="steps" if args.save_steps else "no",
        save_steps=args.save_steps or 500,
        gradient_checkpointing=args.gradient_checkpointing,
        seed=args.seed,
        report_to="none",
        **common.precision_flags(),
    )
    log_path = args.out / "log.jsonl"
    args.out.mkdir(parents=True, exist_ok=True)
    started = time.time()
    stopped_by_time: list[bool] = []

    class StepLog(TrainerCallback):
        """Despues de cada registro, deja las metricas del paso (perdida, margenes, exactitud)."""

        def on_log(self, _args, state, _control, logs=None, **kwargs):
            row = {"paso": state.global_step, "minutos": round((time.time() - started) / 60, 2), **(logs or {})}
            with log_path.open("a", encoding="utf-8") as handle:
                handle.write(json.dumps(row, ensure_ascii=False, default=str) + chr(10))

    class TimeLimit(TrainerCallback):
        """Detiene el entrenamiento al cumplirse --max-minutes; el resto del script guarda como siempre."""

        def on_step_end(self, _args, state, control, **kwargs):
            if args.max_minutes and (time.time() - started) / 60 >= args.max_minutes and not stopped_by_time:
                stopped_by_time.append(True)
                control.should_training_stop = True
                print(f"Se cumplieron {args.max_minutes} minutos: se detiene en el paso {state.global_step}.", flush=True)

    extra = {}
    trainer_class = DPOTrainer
    if masked:
        collator_class, trainer_class = masked_classes()
        if tokenizer.pad_token_id is None:
            tokenizer.pad_token = tokenizer.eos_token
        extra["data_collator"] = collator_class(
            pad_token_id=tokenizer.pad_token_id,
            max_length=config.max_length,
            truncation_mode=config.truncation_mode,
            pad_to_multiple_of=config.pad_to_multiple_of,
        )
    trainer = trainer_class(
        model=model,
        args=config,
        train_dataset=dataset,
        processing_class=tokenizer,
        peft_config=common.lora_config(args),
        callbacks=[StepLog(), TimeLimit()],
        **extra,
    )
    started = time.time()  # el tiempo cuenta desde aqui, sin la carga del modelo ni la tokenizacion
    trainer.train()

    trainer.model.save_pretrained(str(args.out / "adapter"))
    tokenizer.save_pretrained(str(args.out / "adapter"))
    common.save_log_history(args.out, trainer.state.log_history)
    common.write_manifest(args.out, "dpo", args, {
        "datos": {"archivo": str(args.data), "sha256": common.file_sha256(args.data), **stats},
        "adaptador_inicial": None if not args.init_adapter else {
            "ruta": str(args.init_adapter), "sha256": adapter_digest(args.init_adapter),
            "fundido_en": model_path,
        },
        "pasos": trainer.state.global_step,
        "detenido_por_tiempo": bool(stopped_by_time),
    })
    print(f"Adaptador guardado en {args.out / 'adapter'}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
