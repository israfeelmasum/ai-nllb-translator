# AI NLLB Translator — Traduttore IA self-hosted

> Traduttore IA veloce e self-hosted per oltre 100 lingue, costruito con FastAPI, FastText, Docker e supporto GPU.

[← English README](../../README.md) · [Tutte le traduzioni](README.md)

---

## ✨ Caratteristiche

- 🌍 **Oltre 200 lingue** — copertura completa di NLLB-200
- ⚡ **Accelerazione GPU** — CUDA + fp16 (fallback automatico su CPU)
- 🧠 **Rilevamento della lingua** — FastText `lid.176` + Unicode
- 🔌 **Compatibile con Google Translate API** — endpoint `/v2/*` e `/v3/*`
- 🔐 **Autenticazione tramite API key**
- 🐳 **Deploy con un comando** — `docker-compose up`
- 📜 **Licenza MIT** — open source

## 🚀 Avvio rapido

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # imposta API_SECRET_KEY
./scripts/download_models.sh
docker-compose up -d
```

L'API è disponibile su **http://localhost:18000** (Swagger UI su `/docs`).

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "Ciao, mondo!", "target_lang": "english"}'
```

## 📜 Licenza

[MIT](../../LICENSE)

---

📖 **Documentazione completa (inglese):** [README.md](../../README.md)
🐛 **Segnala un bug:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **Migliora questa traduzione:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
