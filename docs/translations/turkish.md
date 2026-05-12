# AI NLLB Translator — Kendi Sunucunda Çalışan AI Çevirmen

> 100'den fazla dil için hızlı, kendi sunucunda çalışan AI çevirmen — FastAPI, FastText, Docker ve GPU desteğiyle.

[← English README](../../README.md) · [Tüm çeviriler](README.md)

---

## ✨ Özellikler

- 🌍 **200+ dil** — Tam NLLB-200 kapsamı
- ⚡ **GPU hızlandırma** — CUDA + fp16 (otomatik CPU geri dönüşü)
- 🧠 **Dil algılama** — FastText `lid.176` + Unicode komut dosyaları
- 🔌 **Google Translate API uyumlu** — `/v2/*` ve `/v3/*` uç noktaları
- 🔐 **API anahtarı kimlik doğrulaması**
- 🐳 **Tek komutla dağıtım** — `docker-compose up`
- 📜 **MIT lisansı** — açık kaynak

## 🚀 Hızlı başlangıç

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # API_SECRET_KEY ayarlayın
./scripts/download_models.sh
docker-compose up -d
```

API **http://localhost:18000** adresinde çalışır (Swagger UI: `/docs`).

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "Merhaba dünya!", "target_lang": "english"}'
```

## 📜 Lisans

[MIT](../../LICENSE)

---

📖 **Tam dokümantasyon (İngilizce):** [README.md](../../README.md)
🐛 **Hata bildir:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **Bu çeviriyi iyileştir:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
