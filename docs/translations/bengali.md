# AI NLLB Translator — স্ব-হোস্টেড AI অনুবাদক

> 100+ ভাষার জন্য দ্রুত স্ব-হোস্টেড AI অনুবাদক — FastAPI, FastText, Docker এবং GPU সাপোর্ট দিয়ে নির্মিত।

[← English README](../../README.md) · [সব অনুবাদ](README.md)

---

## ✨ বৈশিষ্ট্য

- 🌍 **২০০+ ভাষা** — NLLB-200 এর সম্পূর্ণ কভারেজ
- ⚡ **GPU ত্বরণ** — CUDA + fp16 (স্বয়ংক্রিয় CPU ফলব্যাক)
- 🧠 **ভাষা সনাক্তকরণ** — FastText `lid.176` + ইউনিকোড স্ক্রিপ্ট
- 🔌 **Google Translate API সামঞ্জস্যপূর্ণ** — `/v2/*` ও `/v3/*` এন্ডপয়েন্ট
- 🔐 **API কী প্রমাণীকরণ**
- 🐳 **এক কমান্ডে ডিপ্লয়মেন্ট** — `docker-compose up`
- 📜 **MIT লাইসেন্স** — ওপেন সোর্স

## 🚀 দ্রুত শুরু

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # API_SECRET_KEY সেট করুন
./scripts/download_models.sh
docker-compose up -d
```

API **http://localhost:18000** এ উপলব্ধ (Swagger UI: `/docs`)।

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "হ্যালো, ওয়ার্ল্ড!", "target_lang": "english"}'
```

## 📜 লাইসেন্স

[MIT](../../LICENSE)

---

📖 **সম্পূর্ণ ডকুমেন্টেশন (ইংরেজি):** [README.md](../../README.md)
🐛 **বাগ রিপোর্ট করুন:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **এই অনুবাদ উন্নত করুন:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
