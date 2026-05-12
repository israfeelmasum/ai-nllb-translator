# AI NLLB Translator — 自托管 AI 翻译服务

> 快速、可自托管的 AI 翻译服务,支持 100+ 种语言,基于 FastAPI、FastText、Docker 构建,支持 GPU 加速。

[← English README](../../README.md) · [所有语言](README.md)

---

## ✨ 特性

- 🌍 **200+ 种语言** — 完整的 NLLB-200 语言覆盖
- ⚡ **GPU 加速** — CUDA + fp16(自动回退 CPU)
- 🧠 **语言检测** — FastText `lid.176` + Unicode 脚本
- 🔌 **兼容 Google 翻译 API** — `/v2/*` 和 `/v3/*` 端点
- 🔐 **API 密钥认证**
- 🐳 **一条命令部署** — `docker-compose up`
- 📜 **MIT 许可证** — 开源

## 🚀 快速开始

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # 设置 API_SECRET_KEY
./scripts/download_models.sh
docker-compose up -d
```

API 在 **http://localhost:18000** 上运行(Swagger UI:`/docs`)。

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "你好,世界!", "target_lang": "english"}'
```

## 📜 许可证

[MIT](../../LICENSE)

---

📖 **完整文档(英文):** [README.md](../../README.md)
🐛 **报告错误:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **改进此翻译:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
