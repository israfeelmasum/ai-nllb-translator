# AI NLLB Translator — स्व-होस्टेड AI अनुवादक

> 100 से अधिक भाषाओं के लिए तेज़, स्व-होस्टेड AI अनुवादक — FastAPI, FastText, Docker और GPU सपोर्ट के साथ निर्मित।

[← English README](../../README.md) · [सभी अनुवाद](README.md)

---

## ✨ विशेषताएँ

- 🌍 **200+ भाषाएँ** — NLLB-200 का पूर्ण कवरेज
- ⚡ **GPU त्वरण** — CUDA + fp16 (स्वचालित CPU फॉलबैक)
- 🧠 **भाषा पहचान** — FastText `lid.176` + Unicode स्क्रिप्ट
- 🔌 **Google Translate API के साथ संगत** — `/v2/*` और `/v3/*` एंडपॉइंट
- 🔐 **API कुंजी प्रमाणीकरण**
- 🐳 **एक कमांड में डिप्लॉयमेंट** — `docker-compose up`
- 📜 **MIT लाइसेंस** — ओपन सोर्स

## 🚀 त्वरित आरंभ

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # API_SECRET_KEY सेट करें
./scripts/download_models.sh
docker-compose up -d
```

API **http://localhost:18000** पर उपलब्ध है (Swagger UI: `/docs`)।

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "नमस्ते दुनिया!", "target_lang": "english"}'
```

## 📜 लाइसेंस

[MIT](../../LICENSE)

---

📖 **पूर्ण दस्तावेज़ (अंग्रेज़ी):** [README.md](../../README.md)
🐛 **बग रिपोर्ट करें:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **इस अनुवाद को सुधारें:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
