# AI NLLB Translator — Samodzielnie hostowany tłumacz AI

> Szybki, samodzielnie hostowany tłumacz AI dla ponad 100 języków — zbudowany z FastAPI, FastText, Docker i wsparciem GPU.

[← English README](../../README.md) · [Wszystkie tłumaczenia](README.md)

---

## ✨ Funkcje

- 🌍 **Ponad 200 języków** — pełne pokrycie NLLB-200
- ⚡ **Akceleracja GPU** — CUDA + fp16 (automatyczny fallback na CPU)
- 🧠 **Wykrywanie języka** — FastText `lid.176` + skrypty Unicode
- 🔌 **Kompatybilność z Google Translate API** — endpointy `/v2/*` i `/v3/*`
- 🔐 **Uwierzytelnianie kluczem API**
- 🐳 **Wdrożenie jedną komendą** — `docker-compose up`
- 📜 **Licencja MIT** — open source

## 🚀 Szybki start

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # ustaw API_SECRET_KEY
./scripts/download_models.sh
docker-compose up -d
```

API działa pod adresem **http://localhost:18000** (Swagger UI: `/docs`).

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "Witaj świecie!", "target_lang": "english"}'
```

## 📜 Licencja

[MIT](../../LICENSE)

---

📖 **Pełna dokumentacja (angielski):** [README.md](../../README.md)
🐛 **Zgłoś błąd:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **Popraw to tłumaczenie:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
