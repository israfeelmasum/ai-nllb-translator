# AI NLLB Translator — Traductor de IA autohospedado

> Traductor de IA rápido y autohospedado para más de 100 idiomas, construido con FastAPI, FastText, Docker y soporte GPU.

[← English README](../../README.md) · [Todas las traducciones](README.md)

---

## ✨ Características

- 🌍 **Más de 200 idiomas** — cobertura completa de NLLB-200
- ⚡ **Aceleración GPU** — CUDA + fp16 (con respaldo automático a CPU)
- 🧠 **Detección de idioma** — FastText `lid.176` + Unicode
- 🔌 **Compatible con Google Translate API** — endpoints `/v2/*` y `/v3/*`
- 🔐 **Autenticación por clave API**
- 🐳 **Despliegue con un solo comando** — `docker-compose up`
- 📜 **Licencia MIT** — código abierto

## 🚀 Inicio rápido

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # edita y configura API_SECRET_KEY
./scripts/download_models.sh
docker-compose up -d
```

La API queda disponible en **http://localhost:18000** (Swagger UI en `/docs`).

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "¡Hola, mundo!", "target_lang": "english"}'
```

## 📜 Licencia

[MIT](../../LICENSE)

---

📖 **Documentación completa (inglés):** [README.md](../../README.md)
🐛 **Reportar un error:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **Mejorar esta traducción:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
