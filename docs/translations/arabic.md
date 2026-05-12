<div dir="rtl">

# AI NLLB Translator — مترجم ذكاء اصطناعي مستضاف ذاتيًا

> مترجم ذكاء اصطناعي سريع ومستضاف ذاتيًا لأكثر من 100 لغة، مبني باستخدام FastAPI و FastText و Docker مع دعم وحدة معالجة الرسومات.

[← English README](../../README.md) · [جميع الترجمات](README.md)

---

## ✨ المميزات

- 🌍 **أكثر من 200 لغة** — تغطية كاملة لنموذج NLLB-200
- ⚡ **تسريع GPU** — CUDA + fp16 (مع رجوع تلقائي إلى المعالج)
- 🧠 **كشف اللغة** — FastText `lid.176` + كتابة Unicode
- 🔌 **متوافق مع Google Translate API** — نقاط النهاية `/v2/*` و `/v3/*`
- 🔐 **مصادقة بمفتاح API**
- 🐳 **نشر بأمر واحد** — `docker-compose up`
- 📜 **رخصة MIT** — مفتوح المصدر

## 🚀 البدء السريع

</div>

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # عيّن API_SECRET_KEY
./scripts/download_models.sh
docker-compose up -d
```

<div dir="rtl">

الـ API متاحة على **http://localhost:18000** (واجهة Swagger على `/docs`).

</div>

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "مرحبا بالعالم!", "target_lang": "english"}'
```

<div dir="rtl">

## 📜 الرخصة

[MIT](../../LICENSE)

---

📖 **التوثيق الكامل (الإنجليزية):** [README.md](../../README.md)
🐛 **الإبلاغ عن خطأ:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **تحسين هذه الترجمة:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)

</div>
