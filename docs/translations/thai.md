# AI NLLB Translator — บริการแปลภาษา AI ที่โฮสต์เอง

> บริการแปลภาษา AI ที่รวดเร็วและโฮสต์เองได้สำหรับมากกว่า 100 ภาษา — สร้างด้วย FastAPI, FastText, Docker และรองรับ GPU

[← English README](../../README.md) · [การแปลทั้งหมด](README.md)

---

## ✨ คุณสมบัติ

- 🌍 **มากกว่า 200 ภาษา** — ครอบคลุม NLLB-200 ทั้งหมด
- ⚡ **เร่งความเร็วด้วย GPU** — CUDA + fp16 (สลับไป CPU อัตโนมัติ)
- 🧠 **ตรวจจับภาษา** — FastText `lid.176` + Unicode scripts
- 🔌 **เข้ากันได้กับ Google Translate API** — `/v2/*` และ `/v3/*`
- 🔐 **การยืนยันตัวตนด้วย API key**
- 🐳 **ติดตั้งด้วยคำสั่งเดียว** — `docker-compose up`
- 📜 **ใบอนุญาต MIT** — โอเพนซอร์ส

## 🚀 เริ่มต้นอย่างรวดเร็ว

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # ตั้งค่า API_SECRET_KEY
./scripts/download_models.sh
docker-compose up -d
```

API พร้อมใช้งานที่ **http://localhost:18000** (Swagger UI: `/docs`)

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "สวัสดีชาวโลก!", "target_lang": "english"}'
```

## 📜 ใบอนุญาต

[MIT](../../LICENSE)

---

📖 **เอกสารฉบับเต็ม (ภาษาอังกฤษ):** [README.md](../../README.md)
🐛 **รายงานข้อบกพร่อง:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **ปรับปรุงการแปลนี้:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
