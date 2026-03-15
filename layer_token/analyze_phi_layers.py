import argparse
import json
from pathlib import Path

import pandas as pd
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer


DEFAULT_MODEL = "microsoft/phi-1_5"


def sanitize_token(token: str) -> str:
    return (
        token.replace("Ġ", "<sp>")
        .replace("Ċ", "<nl>")
        .replace("▁", "<sp>")
        .replace("\n", "\\n")
        .replace("\r", "\\r")
        .replace("\t", "\\t")
    )


def build_classification_prompt(text: str) -> str:
    emotions = (
        "anger, boredom, disgust, fear, guilt, joy, pride, relief, sadness, "
        "shame, surprise, trust, neutral"
    )
    return (
        f"Consider this list of emotions: {emotions}. "
        f"What are the inferred emotions in the following contexts? "
        f"Context: {text} Answer:"
    )


def top_dimensions(vec: torch.Tensor, k: int = 8):
    values, indices = torch.topk(vec.abs(), k=min(k, vec.numel()))
    return [
        {
            "dim": int(dim),
            "value": float(vec[dim].item()),
            "abs_value": float(abs(vec[dim].item())),
        }
        for dim in indices.tolist()
    ]


def top_predictions(logits: torch.Tensor, tokenizer, k: int = 10):
    probs = torch.softmax(logits, dim=-1)
    values, indices = torch.topk(probs, k=min(k, probs.numel()))
    out = []
    for token_id, prob in zip(indices.tolist(), values.tolist()):
        out.append(
            {
                "token_id": int(token_id),
                "token": sanitize_token(tokenizer.decode([token_id])),
                "probability": float(prob),
            }
        )
    return out


def token_table(input_ids: torch.Tensor, tokenizer):
    tokens = tokenizer.convert_ids_to_tokens(input_ids.tolist())
    rows = []
    for i, (token_id, token) in enumerate(zip(input_ids.tolist(), tokens)):
        rows.append(
            {
                "position": i,
                "token_id": int(token_id),
                "token": sanitize_token(token),
                "decoded": sanitize_token(tokenizer.decode([token_id])),
            }
        )
    return rows


def layer_stats(hidden_states: tuple[torch.Tensor, ...], focus_token_index: int):
    stats = []
    prev = None
    for layer_idx, layer_tensor in enumerate(hidden_states):
        layer_tensor = layer_tensor[0].detach().float().cpu()
        focus_vec = layer_tensor[focus_token_index]

        entry = {
            "layer_index": layer_idx,
            "kind": "embedding" if layer_idx == 0 else "transformer_block_output",
            "shape": list(layer_tensor.shape),
            "token_norm_mean": float(layer_tensor.norm(dim=-1).mean().item()),
            "token_norm_std": float(layer_tensor.norm(dim=-1).std().item()),
            "token_norm_max": float(layer_tensor.norm(dim=-1).max().item()),
            "focus_token_norm": float(focus_vec.norm().item()),
            "focus_token_mean": float(focus_vec.mean().item()),
            "focus_token_std": float(focus_vec.std().item()),
            "focus_token_max_abs": float(focus_vec.abs().max().item()),
            "focus_token_top_dims": top_dimensions(focus_vec),
        }

        if prev is not None:
            prev_focus = prev[focus_token_index]
            delta = focus_vec - prev_focus
            cosine = torch.nn.functional.cosine_similarity(
                focus_vec.unsqueeze(0), prev_focus.unsqueeze(0), dim=-1
            ).item()
            entry["focus_delta_l2"] = float(delta.norm().item())
            entry["focus_delta_mean_abs"] = float(delta.abs().mean().item())
            entry["focus_cosine_to_previous"] = float(cosine)
            entry["focus_delta_top_dims"] = top_dimensions(delta)
        else:
            entry["focus_delta_l2"] = None
            entry["focus_delta_mean_abs"] = None
            entry["focus_cosine_to_previous"] = None
            entry["focus_delta_top_dims"] = []

        stats.append(entry)
        prev = layer_tensor
    return stats


def write_markdown_report(path: Path, report: dict):
    lines = []
    lines.append("# Phi Layer Walkthrough")
    lines.append("")
    lines.append("## Run Setup")
    lines.append("")
    lines.append(f"- Model: `{report['model_id']}`")
    lines.append(f"- Device: `{report['device']}`")
    lines.append(f"- Dataset: `{report['dataset_name']}`")
    lines.append(f"- Row index: `{report['row_index']}`")
    lines.append(f"- Emotion label: `{report['emotion']}`")
    lines.append(f"- Focus token index: `{report['focus_token_index']}`")
    lines.append(f"- Focus token: `{report['focus_token']}`")
    lines.append(f"- Prompt mode: `{report['prompt_mode']}`")
    lines.append("")
    lines.append("## Text")
    lines.append("")
    lines.append("### Source Text")
    lines.append("")
    lines.append(report["source_text"])
    lines.append("")
    lines.append("### Model Input")
    lines.append("")
    lines.append(report["model_input"])
    lines.append("")
    lines.append("## Activation Notes")
    lines.append("")
    lines.append(
        "Activation here means the hidden-state vector for each token at a given layer. "
        "Each layer transforms token vectors, so the numbers below show how the chosen token's representation changes."
    )
    lines.append("")
    lines.append("## Tokens")
    lines.append("")
    lines.append("| pos | token_id | token | decoded |")
    lines.append("| --- | ---: | --- | --- |")
    for row in report["tokens"]:
        lines.append(
            f"| {row['position']} | {row['token_id']} | `{row['token']}` | `{row['decoded']}` |"
        )
    lines.append("")
    lines.append("## Final Next-Token Predictions")
    lines.append("")
    lines.append("| rank | token_id | token | probability |")
    lines.append("| --- | ---: | --- | ---: |")
    for i, pred in enumerate(report["top_next_tokens"], start=1):
        lines.append(
            f"| {i} | {pred['token_id']} | `{pred['token']}` | {pred['probability']:.6f} |"
        )
    lines.append("")
    lines.append("## Layer Summary")
    lines.append("")
    lines.append(
        "| layer | kind | focus_norm | delta_l2 | cosine_prev | mean_abs_delta | max_abs |"
    )
    lines.append("| ---: | --- | ---: | ---: | ---: | ---: | ---: |")
    for item in report["layers"]:
        delta = "NA" if item["focus_delta_l2"] is None else f"{item['focus_delta_l2']:.4f}"
        cosine = (
            "NA"
            if item["focus_cosine_to_previous"] is None
            else f"{item['focus_cosine_to_previous']:.4f}"
        )
        mean_abs = (
            "NA"
            if item["focus_delta_mean_abs"] is None
            else f"{item['focus_delta_mean_abs']:.6f}"
        )
        lines.append(
            f"| {item['layer_index']} | {item['kind']} | {item['focus_token_norm']:.4f} | "
            f"{delta} | {cosine} | {mean_abs} | {item['focus_token_max_abs']:.4f} |"
        )
    lines.append("")
    lines.append("## Per-Layer Focus Token Detail")
    lines.append("")
    for item in report["layers"]:
        lines.append(f"### Layer {item['layer_index']} - {item['kind']}")
        lines.append("")
        lines.append(
            f"- Focus token norm: `{item['focus_token_norm']:.4f}`; "
            f"mean: `{item['focus_token_mean']:.6f}`; std: `{item['focus_token_std']:.6f}`; "
            f"max abs: `{item['focus_token_max_abs']:.4f}`"
        )
        if item["focus_cosine_to_previous"] is not None:
            lines.append(
                f"- Change vs previous layer: cosine `{item['focus_cosine_to_previous']:.4f}`, "
                f"delta L2 `{item['focus_delta_l2']:.4f}`, mean abs delta `{item['focus_delta_mean_abs']:.6f}`"
            )
        top_dims = ", ".join(
            [f"{d['dim']}:{d['value']:.4f}" for d in item["focus_token_top_dims"]]
        )
        lines.append(f"- Top active dimensions: {top_dims}")
        if item["focus_delta_top_dims"]:
            top_delta_dims = ", ".join(
                [f"{d['dim']}:{d['value']:.4f}" for d in item["focus_delta_top_dims"]]
            )
            lines.append(f"- Top changed dimensions: {top_delta_dims}")
        lines.append("")

    path.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", default="enVent_gen_Data.csv")
    parser.add_argument("--row_index", type=int, default=0)
    parser.add_argument("--model_id", default=DEFAULT_MODEL)
    parser.add_argument("--device", choices=["auto", "cuda", "cpu"], default="auto")
    parser.add_argument("--focus_token", choices=["last", "first"], default="last")
    parser.add_argument("--with_prompt", action="store_true")
    parser.add_argument("--output_dir", default="outputs")
    args = parser.parse_args()

    base_dir = Path(__file__).resolve().parent
    dataset_path = (base_dir / args.dataset).resolve()
    output_dir = (base_dir / args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    if args.device == "auto":
        device = "cuda" if torch.cuda.is_available() else "cpu"
    else:
        device = args.device

    df = pd.read_csv(dataset_path, encoding="ISO-8859-1")
    row = df.iloc[args.row_index]
    source_text = str(row["hidden_emo_text"])
    model_input = build_classification_prompt(source_text) if args.with_prompt else source_text

    tokenizer = AutoTokenizer.from_pretrained(args.model_id)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    dtype = torch.float16 if device == "cuda" else torch.float32
    model = AutoModelForCausalLM.from_pretrained(
        args.model_id,
        torch_dtype=dtype,
        low_cpu_mem_usage=True,
    ).to(device)
    model.eval()

    encoded = tokenizer(model_input, return_tensors="pt")
    input_ids = encoded["input_ids"][0]
    encoded = {k: v.to(device) for k, v in encoded.items()}

    with torch.no_grad():
        outputs = model(**encoded, output_hidden_states=True, use_cache=False)

    tokens = token_table(input_ids.cpu(), tokenizer)
    focus_token_index = len(tokens) - 1 if args.focus_token == "last" else 0
    layers = layer_stats(outputs.hidden_states, focus_token_index=focus_token_index)
    next_token_logits = outputs.logits[0, -1].detach().float().cpu()

    report = {
        "model_id": args.model_id,
        "device": device,
        "dataset_name": dataset_path.name,
        "row_index": int(args.row_index),
        "emotion": str(row["emotion"]),
        "source_text": source_text,
        "model_input": model_input,
        "prompt_mode": "classification_prompt" if args.with_prompt else "raw_text",
        "focus_token_index": int(focus_token_index),
        "focus_token": tokens[focus_token_index]["token"],
        "tokens": tokens,
        "top_next_tokens": top_predictions(next_token_logits, tokenizer),
        "layers": layers,
    }

    stem = f"row_{args.row_index}_{args.model_id.split('/')[-1].replace('-', '_')}"
    if args.with_prompt:
        stem += "_prompt"
    json_path = output_dir / f"{stem}.json"
    md_path = output_dir / f"{stem}.md"
    token_csv_path = output_dir / f"{stem}_tokens.csv"
    layer_csv_path = output_dir / f"{stem}_layers.csv"
    tensor_path = output_dir / f"{stem}_hidden_states.pt"

    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    write_markdown_report(md_path, report)
    pd.DataFrame(tokens).to_csv(token_csv_path, index=False, encoding="utf-8")
    pd.DataFrame(
        [
            {
                k: v
                for k, v in layer.items()
                if k not in {"focus_token_top_dims", "focus_delta_top_dims", "shape"}
            }
            for layer in layers
        ]
    ).to_csv(layer_csv_path, index=False, encoding="utf-8")
    torch.save(
        {
            "model_id": args.model_id,
            "dataset_name": dataset_path.name,
            "row_index": int(args.row_index),
            "emotion": str(row["emotion"]),
            "source_text": source_text,
            "model_input": model_input,
            "tokens": tokens,
            "input_ids": input_ids.cpu(),
            "hidden_states": [layer[0].detach().float().cpu() for layer in outputs.hidden_states],
        },
        tensor_path,
    )

    print(f"Saved JSON report to: {json_path}")
    print(f"Saved Markdown report to: {md_path}")
    print(f"Saved token table to: {token_csv_path}")
    print(f"Saved layer summary to: {layer_csv_path}")
    print(f"Saved raw hidden states to: {tensor_path}")
    print(f"Processed row {args.row_index} from {dataset_path.name} with {len(tokens)} tokens.")


if __name__ == "__main__":
    main()
