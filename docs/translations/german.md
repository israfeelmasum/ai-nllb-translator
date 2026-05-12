# AI NLLB Translator — Selbst gehosteter KI-Übersetzer

> Schneller, selbst gehosteter KI-Übersetzer für über 100 Sprachen — gebaut mit FastAPI, FastText, Docker und GPU-Unterstützung.

[← English README](../../README.md) · [Alle Übersetzungen](README.md)

---

## ✨ Funktionen

- 🌍 **Über 200 Sprachen** — vollständige NLLB-200-Abdeckung
- ⚡ **GPU-Beschleunigung** — CUDA + fp16 (automatischer CPU-Fallback)
- 🧠 **Spracherkennung** — FastText `lid.176` + Unicode-Skripte
- 🔌 **Google-Translate-API-kompatibel** — `/v2/*` und `/v3/*` Endpoints
- 🔐 **API-Key-Authentifizierung**
- 🐳 **Deployment mit einem Befehl** — `docker-compose up`
- 📜 **MIT-Lizenz** — Open Source

## 🚀 Schnellstart

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # API_SECRET_KEY setzen
./scripts/download_models.sh
docker-compose up -d
```

Die API läuft auf **http://localhost:18000** (Swagger UI unter `/docs`).

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "Hallo Welt!", "target_lang": "english"}'
```

## 📜 Lizenz

[MIT](../../LICENSE)

---

📖 **Vollständige Dokumentation (Englisch):** [README.md](../../README.md)
🐛 **Fehler melden:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **Diese Übersetzung verbessern:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
