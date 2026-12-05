"""Formato nativo con la plantilla real de Qwen3-1.7B (variante C de auditoria_tool_calling.md).

Necesita `transformers` y el tokenizer en la cache de Hugging Face; si faltan, se salta.
Correr con:
    HF_HUB_OFFLINE=1 uv run --with transformers --with jinja2 python -m pytest tests/test_qwen_template.py
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

from test_reward import MAIN, calls_text, final_text, observations  # noqa: E402

from inventory_harness import training_prep as prep  # noqa: E402
from inventory_harness.prompts import render_prompt  # noqa: E402
from inventory_harness.tools import TOOL_SCHEMA  # noqa: E402

transformers = pytest.importorskip("transformers")

PLAN = "PLAN-DE-LA-RONDA-1"


@pytest.fixture(scope="module")
def tokenizer():
    os.environ.setdefault("HF_HUB_OFFLINE", "1")
    try:
        return transformers.AutoTokenizer.from_pretrained(os.environ.get("QWEN_TOKENIZER", "Qwen/Qwen3-1.7B"))
    except Exception as exc:  # sin red ni cache
        pytest.skip(f"tokenizer de Qwen3-1.7B no disponible: {type(exc).__name__}")


def first_round(instance=MAIN):
    calls = calls_text(instance)
    return [
        {"role": "user", "content": render_prompt(instance, "tools")},
        {"role": "assistant", "content": f"<think>\n{PLAN}\n</think>\n\n{calls}"},
        *observations(instance, calls),
    ]


def render(tokenizer, messages, **options):
    return tokenizer.apply_chat_template(
        messages, tools=TOOL_SCHEMA, tokenize=False, enable_thinking=True, **options
    )


def test_round_two_keeps_the_reasoning_of_round_one(tokenizer):
    rendered = render(tokenizer, first_round(), add_generation_prompt=True)
    assert PLAN in rendered
    assert rendered.endswith("<|im_start|>assistant\n")


def test_schema_goes_to_the_system_block_and_results_to_tool_response(tokenizer):
    rendered = render(tokenizer, first_round(), add_generation_prompt=True)
    system = rendered[: rendered.index("<|im_start|>user")]
    assert '"name": "get_inventory"' in system and "<tools>" in system
    n_calls = len(observations(MAIN, calls_text(MAIN)))
    assert rendered.count("<tool_response>") == n_calls
    # Solo un turno `user` con contenido propio: el prompt. Los demas son resultados.
    turns = rendered.split("<|im_start|>user\n")[1:]
    assert sum(not turn.startswith("<tool_response>") for turn in turns) == 1


def test_the_old_format_loses_the_reasoning(tokenizer):
    """Por que se cambio: un `user` con los resultados hace que la plantilla borre el plan."""
    messages = first_round()
    old = messages[:2] + [{"role": "user", "content": "<tool_result>{}</tool_result>"}]
    assert PLAN not in render(tokenizer, old, add_generation_prompt=True)


def test_sft_learns_only_the_last_assistant_turn_with_the_schema_in_context(tokenizer):
    messages = first_round() + [{"role": "assistant", "content": f"<think>\nB\n</think>\n\n{final_text(MAIN)}"}]
    examples = prep.conversation_examples(messages)
    assert len(examples) == 2
    example = prep.tokenize_example(tokenizer, examples[-1], max_length=8192, tools=prep.chat_tools("tools"))
    learned = tokenizer.decode([t for t, label in zip(example["input_ids"], example["labels"]) if label != -100])
    assert "<answer>" in learned and "<tool_response>" not in learned and PLAN not in learned
    context = tokenizer.decode(example["input_ids"])
    assert '"name": "get_inventory"' in context and PLAN in context


def test_dpo_masks_the_tool_results_and_keeps_both_rounds(tokenizer):
    """El par DPO `tools`: prompt igual al de la generacion y perdida solo en el asistente."""
    side = first_round()[1:]
    row = {
        "prompt": render_prompt(MAIN, "tools"),
        "condition": "tools",
        "chosen": side + [{"role": "assistant", "content": f"<think>\nB\n</think>\n\n{final_text(MAIN)}"}],
        "rejected": side + [{"role": "assistant", "content": "<think>\nC\n</think>\n\nsin respuesta"}],
    }
    example = prep.dpo_tokenize(tokenizer, row)
    prompt = tokenizer.apply_chat_template(
        [{"role": "user", "content": row["prompt"]}], tools=TOOL_SCHEMA, tokenize=False,
        add_generation_prompt=True, enable_thinking=True,
    )
    assert tokenizer.decode(example["prompt_ids"]) == prompt
    for name in ("chosen", "rejected"):
        ids, mask = example[f"{name}_ids"], example[f"{name}_loss_mask"]
        learned = tokenizer.decode([t for t, flag in zip(ids, mask) if flag])
        skipped = tokenizer.decode([t for t, flag in zip(ids, mask) if not flag])
        assert PLAN in learned and "<tool_call>" in learned
        assert "<tool_response>" not in learned and '"physical_stock"' not in learned
        assert "<tool_response>" in skipped and '"physical_stock"' in skipped
        assert learned.count("<|im_end|>") == 2
    assert "<answer>" in tokenizer.decode(example["chosen_ids"])
