# AI NLLB Translator — Penerjemah AI Self-Hosted

> Penerjemah AI cepat dan self-hosted untuk 100+ bahasa — dibangun dengan FastAPI, FastText, Docker, dan dukungan GPU.

[← English README](../../README.md) · [Semua terjemahan](README.md)

---

## ✨ Fitur

- 🌍 **200+ bahasa** — Cakupan penuh NLLB-200
- ⚡ **Akselerasi GPU** — CUDA + fp16 (fallback CPU otomatis)
- 🧠 **Deteksi bahasa** — FastText `lid.176` + skrip Unicode
- 🔌 **Kompatibel dengan Google Translate API** — endpoint `/v2/*` dan `/v3/*`
- 🔐 **Autentikasi kunci API**
- 🐳 **Deployment satu perintah** — `docker-compose up`
- 📜 **Lisensi MIT** — open source

## 🚀 Mulai cepat

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # atur API_SECRET_KEY
./scripts/download_models.sh
docker-compose up -d
```

API tersedia di **http://localhost:18000** (Swagger UI: `/docs`).

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "Halo, dunia!", "target_lang": "english"}'
```

## 📜 Lisensi

[MIT](../../LICENSE)

---

📖 **Dokumentasi lengkap (bahasa Inggris):** [README.md](../../README.md)
🐛 **Laporkan bug:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **Tingkatkan terjemahan ini:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
