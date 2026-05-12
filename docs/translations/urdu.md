<div dir="rtl">

# AI NLLB Translator — سیلف-ہوسٹڈ AI مترجم

> 100+ زبانوں کے لیے تیز، سیلف-ہوسٹڈ AI مترجم — FastAPI، FastText، Docker اور GPU سپورٹ کے ساتھ بنایا گیا۔

[← English README](../../README.md) · [تمام تراجم](README.md)

---

## ✨ خصوصیات

- 🌍 **200+ زبانیں** — NLLB-200 کی مکمل کوریج
- ⚡ **GPU ایکسلریشن** — CUDA + fp16 (خودکار CPU فال بیک)
- 🧠 **زبان کی شناخت** — FastText `lid.176` + Unicode اسکرپٹ
- 🔌 **Google Translate API کے ساتھ مطابقت** — `/v2/*` اور `/v3/*` اینڈ پوائنٹس
- 🔐 **API کی شناخت**
- 🐳 **ایک کمانڈ سے تعیناتی** — `docker-compose up`
- 📜 **MIT لائسنس** — اوپن سورس

## 🚀 فوری آغاز

</div>

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # API_SECRET_KEY سیٹ کریں
./scripts/download_models.sh
docker-compose up -d
```

<div dir="rtl">

API **http://localhost:18000** پر دستیاب ہے (Swagger UI: `/docs`)۔

</div>

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "ہیلو، دنیا!", "target_lang": "english"}'
```

<div dir="rtl">

## 📜 لائسنس

[MIT](../../LICENSE)

---

📖 **مکمل دستاویزات (انگریزی):** [README.md](../../README.md)
🐛 **بگ رپورٹ کریں:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **یہ ترجمہ بہتر بنائیں:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)

</div>
