# AI NLLB Translator — 自架設 AI 翻譯服務

> 快速、可自架設的 AI 翻譯服務,支援超過 100 種語言,基於 FastAPI、FastText、Docker 構建,支援 GPU 加速。

[← English README](../../README.md) · [所有語言](README.md)

---

## ✨ 特色

- 🌍 **超過 200 種語言** — 完整的 NLLB-200 語言覆蓋
- ⚡ **GPU 加速** — CUDA + fp16(自動回退 CPU)
- 🧠 **語言偵測** — FastText `lid.176` + Unicode 文字
- 🔌 **相容 Google 翻譯 API** — `/v2/*` 與 `/v3/*` 端點
- 🔐 **API 金鑰認證**
- 🐳 **一條指令部署** — `docker-compose up`
- 📜 **MIT 授權條款** — 開源

## 🚀 快速開始

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # 設定 API_SECRET_KEY
./scripts/download_models.sh
docker-compose up -d
```

API 於 **http://localhost:18000** 啟動(Swagger UI:`/docs`)。

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "你好,世界!", "target_lang": "english"}'
```

## 📜 授權條款

[MIT](../../LICENSE)

---

📖 **完整文件(英文):** [README.md](../../README.md)
🐛 **回報問題:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **改善此翻譯:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
