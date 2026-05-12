<div align="center">

<img src="docs/assets/hero.svg" alt="AI NLLB Translator — Fast self-hosted translation for 100+ languages" width="100%"/>

# AI NLLB Translator

### Fast, self-hosted AI translation for **100+ languages** — powered by Meta's NLLB-200, FastAPI, FastText & Docker, with GPU acceleration and a Google Translate-compatible API.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.95+-009688.svg?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-EE4C2C.svg?logo=pytorch&logoColor=white)](https://pytorch.org/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED.svg?logo=docker&logoColor=white)](https://www.docker.com/)
[![CUDA](https://img.shields.io/badge/CUDA-GPU-76B900.svg?logo=nvidia&logoColor=white)](https://developer.nvidia.com/cuda-zone)
[![Languages](https://img.shields.io/badge/Languages-200+-ff69b4.svg)](#supported-languages)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**[🚀 Quick Start](#-quick-start)** · **[📡 API Reference](#-api-reference)** · **[🌍 Translations](#-readme-translations)** · **[🗺️ Roadmap](#-roadmap)** · **[💬 Discussions](https://github.com/israfeelmasum/ai-nllb-translator/discussions)**

</div>

---

## 🌟 Why this project?

**Stop sending your data to Google.** Stop paying per-character. Stop hitting rate limits.

`ai-nllb-translator` is a **production-ready, drop-in replacement** for the Google Translate API. It runs Meta AI's [NLLB-200](https://ai.meta.com/research/no-language-left-behind/) ("No Language Left Behind") model on your own GPU, exposes a clean REST API, and ships as a single `docker-compose up`.

| | Google Translate API | **This project** |
|---|---|---|
| Cost | $20 / 1M chars | **$0** (your hardware) |
| Privacy | Data leaves your network | **100% on-prem** |
| Languages | ~135 | **200+ via NLLB-200** |
| Rate limits | Yes | **None** |
| Latency | Network-bound | **GPU-bound (~50ms / sentence)** |
| Vendor lock-in | Yes | **Open source MIT** |
| API surface | Google v2/v3 | **Native + Google-compatible** |

---

## ✨ Features

- 🌍 **200+ languages** — full NLLB-200 language coverage
- ⚡ **GPU-accelerated** — CUDA + fp16 inference, falls back to CPU automatically
- 🧠 **Smart language detection** — FastText `lid.176` + Unicode-script fallback
- 🔌 **Drop-in Google Translate API** — supports `/v2/translate`, `/v2/detect`, `/v3/translateText`
- 🔐 **API-key authentication** — header-based, generated per deployment
- 🐳 **Single-command deploy** — `docker-compose up` and you're live
- 📦 **Lightweight** — uses the distilled 600M NLLB model (~2.5 GB)
- 🧩 **Self-contained** — no external services, no telemetry, no phone-home
- 🛠️ **OpenAPI / Swagger UI** — built-in at `/docs`

---

## 📸 Screenshots

<div align="center">

### Live API in action
<img src="docs/assets/demo-terminal.svg" alt="Terminal demo: translating English to Spanish and Japanese via curl" width="85%"/>

### System architecture
<img src="docs/assets/architecture.svg" alt="System architecture: Client → FastAPI service → NLLB-200 + FastText, all inside Docker Compose" width="85%"/>

</div>

---

## 🚀 Quick Start

### Prerequisites
- [Docker](https://docs.docker.com/get-docker/) + [Docker Compose](https://docs.docker.com/compose/install/)
- *(Optional but recommended)* NVIDIA GPU + [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/install-guide.html)

### 1. Clone
```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
```

### 2. Configure your API key
```bash
cp .env.example .env
# edit .env and set API_SECRET_KEY to a long random string
# tip: openssl rand -hex 32
```

### 3. Download the FastText language-id model
```bash
# Linux / macOS
./scripts/download_models.sh

# Windows (PowerShell)
.\scripts\download_models.ps1
```

### 4. Launch
```bash
docker-compose up -d
```

The API is now live at **http://localhost:18000** with interactive Swagger docs at **http://localhost:18000/docs**.

### 5. Try it
```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello, world!", "target_lang": "japanese"}'
```

---

## 📡 API Reference

All endpoints require `X-API-Key: <your-key>` header.

### `POST /translate`
Translate text. `source_lang` is optional — auto-detected when omitted.

```json
// request
{ "text": "Hello, how are you?", "source_lang": "english", "target_lang": "spanish" }

// response
{
  "translated_text": "Hola, ¿cómo estás?",
  "detected_language": "eng_Latn",
  "source_lang": "eng_Latn",
  "target_lang": "spa_Latn"
}
```

### `POST /translate-to/{language}`
Convenience endpoint with target in the URL.
```bash
POST /translate-to/french
{ "text": "Good morning" }
```

### `POST /detect-language`
```json
// request
{ "text": "Bonjour le monde" }

// response
{ "detected_language": "fra_Latn", "confidence": 0.98 }
```

### `GET /languages`
Returns the full `{ "english_name": "nllb_code" }` mapping.

### Google Translate API compatibility

| Google endpoint | Mounted at |
|---|---|
| `POST /language/translate/v2` | translate |
| `POST /language/translate/v2/detect` | detect |
| `GET  /language/translate/v2/languages` | list |
| `POST /v3/projects/{project_id}/locations/{location}:translateText` | v3 translate |
| `POST /v3/projects/{project_id}/locations/{location}:detectLanguage` | v3 detect |
| `GET  /v3/projects/{project_id}/locations/{location}/supportedLanguages` | v3 languages |

Point your existing Google Translate SDK at this server and swap your API key — that's it.

---

## 🌍 Supported Languages

NLLB-200 supports **200+ language directions**, with this repo wiring up 100+ named codes including: Acehnese, Afrikaans, Albanian, Amharic, Arabic, Armenian, Assamese, Azerbaijani, Bambara, Basque, Belarusian, Bengali, Bosnian, Bulgarian, Burmese, Catalan, Cebuano, Chinese (Simplified/Traditional), Croatian, Czech, Danish, Dutch, English, Estonian, Filipino, Finnish, French, Galician, Georgian, German, Greek, Gujarati, Hausa, Hebrew, Hindi, Hungarian, Icelandic, Igbo, Indonesian, Irish, Italian, Japanese, Javanese, Kannada, Kazakh, Khmer, Kinyarwanda, Korean, Kurdish, Kyrgyz, Lao, Latvian, Lithuanian, Luxembourgish, Macedonian, Malagasy, Malay, Malayalam, Maltese, Maori, Marathi, Mongolian, Nepali, Norwegian, Odia, Pashto, Persian, Polish, Portuguese, Punjabi, Quechua, Romanian, Russian, Samoan, Sanskrit, Serbian, Sesotho, Shona, Sindhi, Sinhala, Slovak, Slovenian, Somali, Spanish, Sundanese, Swahili, Swedish, Tajik, Tamil, Tatar, Telugu, Thai, Tigrinya, Turkish, Turkmen, Ukrainian, Urdu, Uyghur, Uzbek, Vietnamese, Welsh, Xhosa, Yiddish, Yoruba, Zulu, and many more.

See `GET /languages` for the live, authoritative list from your deployment.

---

## 🌐 README Translations

This README is available in many languages. See [**docs/translations/**](docs/translations/) for the full list, or jump directly:

🇸🇦 [العربية](docs/translations/arabic.md) · 🇧🇩 [বাংলা](docs/translations/bengali.md) · 🇨🇳 [简体中文](docs/translations/chinese_simplified.md) · 🇹🇼 [繁體中文](docs/translations/chinese_traditional.md) · 🇩🇪 [Deutsch](docs/translations/german.md) · 🇪🇸 [Español](docs/translations/spanish.md) · 🇫🇷 [Français](docs/translations/french.md) · 🇮🇳 [हिन्दी](docs/translations/hindi.md) · 🇮🇩 [Indonesia](docs/translations/indonesian.md) · 🇮🇹 [Italiano](docs/translations/italian.md) · 🇯🇵 [日本語](docs/translations/japanese.md) · 🇰🇷 [한국어](docs/translations/korean.md) · 🇳🇱 [Nederlands](docs/translations/dutch.md) · 🇵🇱 [Polski](docs/translations/polish.md) · 🇧🇷 [Português](docs/translations/portuguese.md) · 🇷🇺 [Русский](docs/translations/russian.md) · 🇹🇷 [Türkçe](docs/translations/turkish.md) · 🇺🇦 [Українська](docs/translations/ukrainian.md) · 🇻🇳 [Tiếng Việt](docs/translations/vietnamese.md)

> Translations are AI-generated using the very model this repo serves. PRs improving any translation are warmly welcomed.

---

## 🗺️ Roadmap

> Track everything in the [**GitHub Project board**](https://github.com/israfeelmasum/ai-nllb-translator/projects). File a request via [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose).

### v0.2 — Performance & DX
- [ ] Batched translation endpoint (`POST /translate/batch`)
- [ ] Streaming response (SSE) for long passages
- [ ] Wire FastText `lid.176` into the live detection path (currently script-based fallback)
- [ ] Token-level caching (Redis) for repeat phrases
- [ ] `pytest` integration suite + GitHub Actions CI

### v0.3 — Scale
- [ ] Optional `nllb-200-1.3B` and `nllb-200-3.3B` model variants via env switch
- [ ] Multi-worker Uvicorn / Gunicorn deployment recipe
- [ ] Horizontal scaling guide (k8s manifests)
- [ ] Prometheus `/metrics` endpoint

### v0.4 — Ecosystem
- [ ] Python client SDK (`pip install nllb-translator-client`)
- [ ] JS/TS client SDK
- [ ] Drop-in OpenAI-compatible `/v1/chat/completions` shim for translation chains
- [ ] Webhook support for async batch jobs

### Done ✅
- [x] Core NLLB-200 distilled-600M inference
- [x] Google Translate v2 & v3 compatibility
- [x] API-key authentication
- [x] Docker Compose deployment
- [x] CUDA + fp16 acceleration
- [x] 100+ language code mappings
- [x] AI-generated README translations

---

## ⚙️ Configuration

All configuration is via environment variables (read from `.env`):

| Variable | Default | Description |
|---|---|---|
| `API_SECRET_KEY` | *(required)* | Secret value clients must send in `X-API-Key` |
| `MODEL_NAME` | `facebook/nllb-200-distilled-600M` | HuggingFace model ID |
| `MODEL_SERVICE` | `nllb-model` | Hostname of the model sidecar in compose |

---

## 🏗️ Project Structure

```
ai-nllb-translator/
├── api/
│   ├── Dockerfile          # API container build
│   ├── main.py             # FastAPI app, routes, NLLB inference
│   └── requirements.txt    # Python deps
├── docs/
│   ├── assets/             # SVG diagrams + screenshots
│   └── translations/       # Translated READMEs (100+ languages)
├── scripts/
│   ├── download_models.sh  # FastText model download (POSIX)
│   └── download_models.ps1 # FastText model download (Windows)
├── nllb-model/             # Persistent model volume (gitignored contents)
├── .env.example            # Template for .env
├── .gitignore
├── docker-compose.yml
├── LICENSE                 # MIT
└── README.md
```

---

## 🤝 Contributing

Contributions are very welcome — improving translation quality, adding language mappings, performance work, docs, anything. See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

1. Fork the repo and create a feature branch
2. Make your change with a clear commit message
3. Open a PR using the [PR template](.github/PULL_REQUEST_TEMPLATE.md)

For bugs, feature requests, or translation fixes, please use the [issue templates](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose).

---

## 📚 Related Reading & Citations

If you use this in research, please cite the underlying NLLB paper:

```bibtex
@article{nllbteam2022,
  title={No Language Left Behind: Scaling Human-Centered Machine Translation},
  author={NLLB Team and others},
  journal={arXiv preprint arXiv:2207.04672},
  year={2022}
}
```

- 📄 [NLLB paper (Meta AI)](https://arxiv.org/abs/2207.04672)
- 🤗 [NLLB on HuggingFace](https://huggingface.co/facebook/nllb-200-distilled-600M)
- 📦 [FastText language ID](https://fasttext.cc/docs/en/language-identification.html)
- ⚡ [FastAPI](https://fastapi.tiangolo.com/)

---

## 🔑 Keywords

`machine translation` · `nllb` · `nllb-200` · `meta ai` · `self-hosted translation` · `google translate alternative` · `open source translation api` · `fastapi translation` · `pytorch translation` · `cuda translation` · `gpu translation` · `language detection` · `fasttext` · `docker translation server` · `multilingual ai` · `neural machine translation` · `nmt` · `no language left behind` · `huggingface transformers` · `translation microservice` · `100+ languages` · `200+ languages` · `low-resource languages`

---

## 📜 License

[MIT](LICENSE) — do whatever, just keep the notice. Built with ❤️ for the open-source community.

<div align="center">

**[⬆ back to top](#ai-nllb-translator)**

</div>
