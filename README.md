# ⚡ Live LLM API Pricing Dataset & Cloud GPU Break-Even Index

**Auto-Updated Daily** (`2026-12-30`) • Tracking **464** active production LLM endpoints in machine-readable [`JSON`](data/llm_pricing_latest.json) and [`CSV`](data/llm_pricing_latest.csv).

👉 **Interactive Token Volume vs. Self-Hosted Cloud GPU Break-Even Calculator:** **[https://tokengpuradar.com](https://tokengpuradar.com)**

### Provider-Specific Break-Even Calculators
- [OpenAI GPT API vs. Cloud GPU Break-Even Calculator](https://tokengpuradar.com/compare/openai-api-vs-cloud-gpu-calculator.html)
- [Anthropic Claude API Cost Calculator & Hosting Alternatives](https://tokengpuradar.com/compare/anthropic-claude-api-cost-calculator.html)
- [DeepSeek API vs. Self-Hosted Runpod / Vast.ai GPU Cost](https://tokengpuradar.com/compare/deepseek-api-vs-self-hosted-gpu.html)
- [Qwen & Meta Llama Cheapest Cloud GPU Hosting Guide](https://tokengpuradar.com/compare/qwen-llama-cheapest-gpu-hosting.html)
- [Google Gemini API Pricing Tracker](https://tokengpuradar.com/compare/google-gemini-api-pricing-tracker.html)
- [Mistral Open Models vLLM GPU Hosting Analysis](https://tokengpuradar.com/compare/mistral-open-models-hosting-guide.html)

---

## 1. Top 20 Lowest-Cost Open-Weight Models (32k+ Context)

| Model | ID | Context | Input ($/1M) | Output ($/1M) | Blended 3:1 ($/1M) | GPU Break-Even |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| Meta: Llama 3.1 8B Instruct | `meta-llama/llama-3.1-8b-instruct` | 131,072 | $0.020 | $0.040 | **$0.025** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| Mistral: Mistral Nemo | `mistralai/mistral-nemo` | 131,072 | $0.029 | $0.030 | **$0.029** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| Mistral: Mistral Nemo (TEE) | `mistralai/mistral-nemo:tee` | 131,072 | $0.030 | $0.030 | **$0.030** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| Qwen: Qwen3.7 Flash | `qwen/qwen3.7-flash` | 1,000,000 | $0.030 | $0.130 | **$0.055** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| Mistral: Mistral Small 3 | `mistralai/mistral-small-24b-instruct-2501` | 32,768 | $0.050 | $0.080 | **$0.058** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| Mistral: Mistral 5 Nano | `mistralai/mistral-5-nano` | 1,048,576 | $0.042 | $0.120 | **$0.061** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| DeepSeek: DeepSeek V4.1 Flash 1017 (batch) | `deepseek/deepseek-v4.1-flash-1017:batch` | 1,048,576 | $0.035 | $0.149 | **$0.064** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| Qwen: Qwen4 35B A3B (TEE) | `qwen/qwen4-35b-a3b:tee` | 1,048,576 | $0.029 | $0.175 | **$0.066** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| Qwen: Qwen4 35B A3B (batch) | `qwen/qwen4-35b-a3b:batch` | 1,048,576 | $0.030 | $0.180 | **$0.068** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| DeepSeek: DeepSeek V4 Flash 0731 (batch) | `deepseek/deepseek-v4-flash-0731:batch` | 1,048,576 | $0.048 | $0.144 | **$0.072** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| DeepSeek: DeepSeek V4.1 Flash 1214 (batch) | `deepseek/deepseek-v4.1-flash-1214:batch` | 1,048,576 | $0.050 | $0.150 | **$0.075** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| DeepSeek: DeepSeek V4.1 Flash (batch) | `deepseek/deepseek-v4.1-flash:batch` | 1,048,576 | $0.050 | $0.150 | **$0.075** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| Mistral: Ministral 3 8B 2512 (batch) | `mistralai/ministral-8b-2512:batch` | 262,144 | $0.075 | $0.075 | **$0.075** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| NVIDIA: Nemotron 3.5 Lightning | `nvidia/nemotron-3.5-lightning` | 262,144 | $0.050 | $0.160 | **$0.077** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| DeepSeek: DeepSeek V4 Flash 0731 | `deepseek/deepseek-v4-flash-0731` | 1,048,576 | $0.060 | $0.180 | **$0.090** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| Qwen: Qwen3.5-9B | `qwen/qwen3.5-9b` | 262,144 | $0.085 | $0.125 | **$0.095** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| DeepSeek: DeepSeek V4.1 Flash | `deepseek/deepseek-v4.1-flash` | 1,048,576 | $0.050 | $0.240 | **$0.098** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| Mistral: Ministral 3 3B 2512 | `mistralai/ministral-3b-2512` | 131,072 | $0.100 | $0.100 | **$0.100** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| DeepSeek: DeepSeek V4.1 Flash 1017 | `deepseek/deepseek-v4.1-flash-1017` | 1,048,576 | $0.040 | $0.300 | **$0.105** | [Calculate GPU Savings →](https://tokengpuradar.com/) |
| Mistral: Mistral Small 3.2 24B | `mistralai/mistral-small-3.2-24b-instruct` | 131,072 | $0.075 | $0.200 | **$0.106** | [Calculate GPU Savings →](https://tokengpuradar.com/) |

## 2. Frontier Proprietary API Pricing Snapshot (OpenAI / Anthropic / Google / xAI)

| Model | Provider | Context | Input ($/1M) | Output ($/1M) | Blended 3:1 ($/1M) | Compare vs. Open GPU |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| Anthropic: Claude Haiku 5.5 (batch) | `anthropic` | 1,000,000 | $0.050 | $0.250 | **$0.100** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Haiku 5.5 | `anthropic` | 1,000,000 | $0.100 | $0.500 | **$0.200** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Haiku 4.5 (batch) | `anthropic` | 200,000 | $0.500 | $2.500 | **$1.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Sonnet 5.6 (batch) | `anthropic` | 1,000,000 | $1.000 | $5.000 | **$2.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Sonnet 5.5 (batch) | `anthropic` | 1,000,000 | $1.000 | $5.000 | **$2.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Sonnet 5 (batch) | `anthropic` | 1,000,000 | $1.000 | $5.000 | **$2.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Haiku 4.5 | `anthropic` | 200,000 | $1.000 | $5.000 | **$2.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Sonnet 4.6 (batch) | `anthropic` | 1,000,000 | $1.500 | $7.500 | **$3.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Opus 5.6 (batch) | `anthropic` | 1,000,000 | $2.000 | $10.000 | **$4.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Sonnet 5.6 | `anthropic` | 1,000,000 | $2.000 | $10.000 | **$4.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Sonnet 5.5 | `anthropic` | 1,000,000 | $2.000 | $10.000 | **$4.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Opus 5.5 (batch) | `anthropic` | 1,000,000 | $2.000 | $10.000 | **$4.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Sonnet 5 | `anthropic` | 1,000,000 | $2.000 | $10.000 | **$4.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Opus 5 (batch) | `anthropic` | 1,000,000 | $2.500 | $12.500 | **$5.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Opus 4.8 (batch) | `anthropic` | 1,000,000 | $2.500 | $12.500 | **$5.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Opus 4.7 (batch) | `anthropic` | 1,000,000 | $2.500 | $12.500 | **$5.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Opus 4.6 (batch) | `anthropic` | 1,000,000 | $2.500 | $12.500 | **$5.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Opus 4.5 (batch) | `anthropic` | 200,000 | $2.500 | $12.500 | **$5.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Sonnet 4.6 | `anthropic` | 1,000,000 | $3.000 | $15.000 | **$6.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Sonnet 4.5 | `anthropic` | 1,000,000 | $3.000 | $15.000 | **$6.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Opus 5.6 | `anthropic` | 1,000,000 | $4.000 | $20.000 | **$8.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Fable 5.2 (batch) | `anthropic` | 1,000,000 | $4.000 | $20.000 | **$8.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Opus 5.5 | `anthropic` | 1,000,000 | $4.000 | $20.000 | **$8.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Fable 5.1 (batch) | `anthropic` | 1,000,000 | $5.000 | $25.000 | **$10.000** | [Compare Break-Even →](https://tokengpuradar.com/) |
| Anthropic: Claude Opus 5 | `anthropic` | 1,000,000 | $5.000 | $25.000 | **$10.000** | [Compare Break-Even →](https://tokengpuradar.com/) |

---

## Quick Programmatic Usage (JSON / CSV)

```bash
curl -sL https://raw.githubusercontent.com/ZhangXLaurence/llm-api-pricing-radar/main/data/llm_pricing_latest.json | jq '.models[:5]'
```

Full interactive filtering, daily token sliders, and live spot cloud GPU rental comparisons are hosted at **[TokenGPU Radar](https://tokengpuradar.com)**.
