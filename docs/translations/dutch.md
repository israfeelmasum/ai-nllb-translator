# AI NLLB Translator — Zelf-gehoste AI-vertaler

> Snelle, zelf-gehoste AI-vertaler voor 100+ talen — gebouwd met FastAPI, FastText, Docker en GPU-ondersteuning.

[← English README](../../README.md) · [Alle vertalingen](README.md)

---

## ✨ Functies

- 🌍 **200+ talen** — volledige NLLB-200-dekking
- ⚡ **GPU-versnelling** — CUDA + fp16 (automatische CPU-fallback)
- 🧠 **Taaldetectie** — FastText `lid.176` + Unicode-scripts
- 🔌 **Compatibel met Google Translate API** — `/v2/*` en `/v3/*` endpoints
- 🔐 **API-sleutel-authenticatie**
- 🐳 **Implementatie met één commando** — `docker-compose up`
- 📜 **MIT-licentie** — open source

## 🚀 Snelle start

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # stel API_SECRET_KEY in
./scripts/download_models.sh
docker-compose up -d
```

De API draait op **http://localhost:18000** (Swagger UI: `/docs`).

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "Hallo wereld!", "target_lang": "english"}'
```

## 📜 Licentie

[MIT](../../LICENSE)

---

📖 **Volledige documentatie (Engels):** [README.md](../../README.md)
🐛 **Rapporteer een bug:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **Verbeter deze vertaling:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
