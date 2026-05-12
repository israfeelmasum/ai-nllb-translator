# AI NLLB Translator — Самостоятельно размещаемый ИИ-переводчик

> Быстрый, самостоятельно размещаемый ИИ-переводчик для более чем 100 языков, построенный на FastAPI, FastText, Docker с поддержкой GPU.

[← English README](../../README.md) · [Все переводы](README.md)

---

## ✨ Возможности

- 🌍 **Более 200 языков** — полное покрытие NLLB-200
- ⚡ **GPU-ускорение** — CUDA + fp16 (автоматический откат на CPU)
- 🧠 **Определение языка** — FastText `lid.176` + Unicode-скрипты
- 🔌 **Совместимость с Google Translate API** — эндпоинты `/v2/*` и `/v3/*`
- 🔐 **Аутентификация по API-ключу**
- 🐳 **Развертывание одной командой** — `docker-compose up`
- 📜 **Лицензия MIT** — открытый исходный код

## 🚀 Быстрый старт

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # установите API_SECRET_KEY
./scripts/download_models.sh
docker-compose up -d
```

API доступен по адресу **http://localhost:18000** (Swagger UI: `/docs`).

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "Привет, мир!", "target_lang": "english"}'
```

## 📜 Лицензия

[MIT](../../LICENSE)

---

📖 **Полная документация (английский):** [README.md](../../README.md)
🐛 **Сообщить об ошибке:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **Улучшить этот перевод:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
