#!/usr/bin/env python3
"""Daily Open-Data LLM API Pricing Dataset & Markdown Leaderboard Builder.

Fetches live per-token pricing across 450+ production LLM endpoints, writes clean JSON & CSV
datasets (`data/llm_pricing_latest.json`, `data/llm_pricing_latest.csv`), and updates `README.md`
with links to the interactive Cloud GPU break-even calculators on https://tokengpuradar.com.
"""

from __future__ import annotations

import csv
import datetime as dt
import json
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
README_PATH = BASE_DIR / "README.md"

OPENROUTER_URL = "https://openrouter.ai/api/v1/models"
SITE_URL = "https://tokengpuradar.com"

OPEN_PREFIXES = (
    "meta-llama/", "deepseek/", "qwen/", "mistralai/", "allenai/",
    "nvidia/", "microsoft/", "nousresearch/", "moonshotai/", "zai-org/", "thudm/",
)


def fetch_models() -> list[dict]:
    req = urllib.request.Request(OPENROUTER_URL, headers={"User-Agent": "Mozilla/5.0 (LLMPricingDataset/1.0)"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = json.loads(resp.read().decode("utf-8"))

    rows = []
    for item in raw.get("data", []):
        mid = str(item.get("id", ""))
        pricing = item.get("pricing") or {}
        try:
            p_in = float(pricing.get("prompt", -1)) * 1_000_000.0
            p_out = float(pricing.get("completion", -1)) * 1_000_000.0
        except (TypeError, ValueError):
            continue
        if p_in < 0 or p_out < 0 or p_in > 500 or p_out > 1000:
            continue
        if ":free" in mid or mid.startswith("openrouter/"):
            continue
        blended = round(0.75 * p_in + 0.25 * p_out, 4)
        if blended <= 0:
            continue
        rows.append({
            "id": mid,
            "name": str(item.get("name") or mid),
            "provider": mid.split("/", 1)[0] if "/" in mid else "other",
            "license_class": "open-weight" if mid.startswith(OPEN_PREFIXES) else "proprietary",
            "input_usd_per_1m": round(p_in, 4),
            "output_usd_per_1m": round(p_out, 4),
            "blended_3to1_usd_per_1m": blended,
            "context_length": int(item.get("context_length") or 0),
        })
    rows.sort(key=lambda r: (r["blended_3to1_usd_per_1m"], -r["context_length"]))
    return rows


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    rows = fetch_models()

    # 1. Write JSON & CSV datasets
    (DATA_DIR / "llm_pricing_latest.json").write_text(
        json.dumps({"updated_at": today, "count": len(rows), "models": rows}, indent=2),
        encoding="utf-8",
    )
    with (DATA_DIR / "llm_pricing_latest.csv").open("w", newline="", encoding="utf-8") as cf:
        writer = csv.DictWriter(cf, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    open_leaders = [r for r in rows if r["license_class"] == "open-weight" and r["context_length"] >= 32000][:20]
    major_closed = [
        r for r in rows
        if r["provider"] in ("openai", "anthropic", "google", "x-ai")
    ]
    major_closed.sort(key=lambda r: (r["provider"], r["blended_3to1_usd_per_1m"]))

    lines = [
        "# ⚡ Live LLM API Pricing Dataset & Cloud GPU Break-Even Index",
        "",
        f"**Auto-Updated Daily** (`{today}`) • Tracking **{len(rows)}** active production LLM endpoints in machine-readable [`JSON`](data/llm_pricing_latest.json) and [`CSV`](data/llm_pricing_latest.csv).",
        "",
        "👉 **Interactive Token Volume vs. Self-Hosted Cloud GPU Break-Even Calculator:** **[https://tokengpuradar.com](https://tokengpuradar.com)**",
        "",
        "### Provider-Specific Break-Even Calculators",
        f"- [OpenAI GPT API vs. Cloud GPU Break-Even Calculator]({SITE_URL}/compare/openai-api-vs-cloud-gpu-calculator.html)",
        f"- [Anthropic Claude API Cost Calculator & Hosting Alternatives]({SITE_URL}/compare/anthropic-claude-api-cost-calculator.html)",
        f"- [DeepSeek API vs. Self-Hosted Runpod / Vast.ai GPU Cost]({SITE_URL}/compare/deepseek-api-vs-self-hosted-gpu.html)",
        f"- [Qwen & Meta Llama Cheapest Cloud GPU Hosting Guide]({SITE_URL}/compare/qwen-llama-cheapest-gpu-hosting.html)",
        f"- [Google Gemini API Pricing Tracker]({SITE_URL}/compare/google-gemini-api-pricing-tracker.html)",
        f"- [Mistral Open Models vLLM GPU Hosting Analysis]({SITE_URL}/compare/mistral-open-models-hosting-guide.html)",
        "",
        "---",
        "",
        "## 1. Top 20 Lowest-Cost Open-Weight Models (32k+ Context)",
        "",
        "| Model | ID | Context | Input ($/1M) | Output ($/1M) | Blended 3:1 ($/1M) | GPU Break-Even |",
        "| :--- | :--- | ---: | ---: | ---: | ---: | :--- |",
    ]
    for r in open_leaders:
        lines.append(
            f"| {r['name']} | `{r['id']}` | {r['context_length']:,} | "
            f"${r['input_usd_per_1m']:.3f} | ${r['output_usd_per_1m']:.3f} | "
            f"**${r['blended_3to1_usd_per_1m']:.3f}** | [Calculate GPU Savings →]({SITE_URL}/) |"
        )

    lines.extend([
        "",
        "## 2. Frontier Proprietary API Pricing Snapshot (OpenAI / Anthropic / Google / xAI)",
        "",
        "| Model | Provider | Context | Input ($/1M) | Output ($/1M) | Blended 3:1 ($/1M) | Compare vs. Open GPU |",
        "| :--- | :--- | ---: | ---: | ---: | ---: | :--- |",
    ])
    for r in major_closed[:25]:
        lines.append(
            f"| {r['name']} | `{r['provider']}` | {r['context_length']:,} | "
            f"${r['input_usd_per_1m']:.3f} | ${r['output_usd_per_1m']:.3f} | "
            f"**${r['blended_3to1_usd_per_1m']:.3f}** | [Compare Break-Even →]({SITE_URL}/) |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## Quick Programmatic Usage (JSON / CSV)",
        "",
        "```bash",
        "curl -sL https://raw.githubusercontent.com/ZhangXLaurence/llm-api-pricing-radar/main/data/llm_pricing_latest.json | jq '.models[:5]'",
        "```",
        "",
        f"Full interactive filtering, daily token sliders, and live spot cloud GPU rental comparisons are hosted at **[TokenGPU Radar]({SITE_URL})**.",
        "",
    ])
    README_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Built dataset with {len(rows)} models.")


if __name__ == "__main__":
    main()
