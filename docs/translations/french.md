# AI NLLB Translator — Traducteur IA auto-hébergé

> Traducteur IA rapide et auto-hébergé pour plus de 100 langues, construit avec FastAPI, FastText, Docker et accélération GPU.

[← English README](../../README.md) · [Toutes les traductions](README.md)

---

## ✨ Fonctionnalités

- 🌍 **Plus de 200 langues** — couverture complète de NLLB-200
- ⚡ **Accélération GPU** — CUDA + fp16 (repli automatique sur CPU)
- 🧠 **Détection de langue** — FastText `lid.176` + Unicode
- 🔌 **Compatible avec l'API Google Translate** — endpoints `/v2/*` et `/v3/*`
- 🔐 **Authentification par clé API**
- 🐳 **Déploiement en une commande** — `docker-compose up`
- 📜 **Licence MIT** — open source

## 🚀 Démarrage rapide

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # éditez et définissez API_SECRET_KEY
./scripts/download_models.sh
docker-compose up -d
```

L'API est disponible sur **http://localhost:18000** (Swagger UI sur `/docs`).

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "Bonjour le monde !", "target_lang": "english"}'
```

## 📜 Licence

[MIT](../../LICENSE)

---

📖 **Documentation complète (anglais) :** [README.md](../../README.md)
🐛 **Signaler un bug :** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **Améliorer cette traduction :** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
