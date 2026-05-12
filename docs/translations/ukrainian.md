# AI NLLB Translator — Самостійно розміщуваний ШІ-перекладач

> Швидкий самостійно розміщуваний ШІ-перекладач для понад 100 мов — побудований на FastAPI, FastText, Docker з підтримкою GPU.

[← English README](../../README.md) · [Усі переклади](README.md)

---

## ✨ Можливості

- 🌍 **Понад 200 мов** — повне покриття NLLB-200
- ⚡ **Прискорення GPU** — CUDA + fp16 (автоматичний відкат на CPU)
- 🧠 **Визначення мови** — FastText `lid.176` + Unicode-скрипти
- 🔌 **Сумісність із Google Translate API** — ендпоінти `/v2/*` та `/v3/*`
- 🔐 **Аутентифікація за API-ключем**
- 🐳 **Розгортання однією командою** — `docker-compose up`
- 📜 **Ліцензія MIT** — відкритий код

## 🚀 Швидкий старт

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # встановіть API_SECRET_KEY
./scripts/download_models.sh
docker-compose up -d
```

API доступний за адресою **http://localhost:18000** (Swagger UI: `/docs`).

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "Привіт, світе!", "target_lang": "english"}'
```

## 📜 Ліцензія

[MIT](../../LICENSE)

---

📖 **Повна документація (англійська):** [README.md](../../README.md)
🐛 **Повідомити про помилку:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **Покращити цей переклад:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
