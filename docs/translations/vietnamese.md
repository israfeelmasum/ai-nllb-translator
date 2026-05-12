# AI NLLB Translator — Trình dịch AI tự lưu trữ

> Trình dịch AI nhanh, tự lưu trữ cho hơn 100 ngôn ngữ — được xây dựng với FastAPI, FastText, Docker và hỗ trợ GPU.

[← English README](../../README.md) · [Tất cả các bản dịch](README.md)

---

## ✨ Tính năng

- 🌍 **Hơn 200 ngôn ngữ** — Bao phủ đầy đủ NLLB-200
- ⚡ **Tăng tốc GPU** — CUDA + fp16 (tự động chuyển về CPU)
- 🧠 **Phát hiện ngôn ngữ** — FastText `lid.176` + chữ viết Unicode
- 🔌 **Tương thích Google Translate API** — endpoint `/v2/*` và `/v3/*`
- 🔐 **Xác thực qua khóa API**
- 🐳 **Triển khai một lệnh** — `docker-compose up`
- 📜 **Giấy phép MIT** — mã nguồn mở

## 🚀 Bắt đầu nhanh

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # đặt API_SECRET_KEY
./scripts/download_models.sh
docker-compose up -d
```

API chạy tại **http://localhost:18000** (Swagger UI: `/docs`).

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "Xin chào, thế giới!", "target_lang": "english"}'
```

## 📜 Giấy phép

[MIT](../../LICENSE)

---

📖 **Tài liệu đầy đủ (tiếng Anh):** [README.md](../../README.md)
🐛 **Báo cáo lỗi:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **Cải thiện bản dịch này:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
