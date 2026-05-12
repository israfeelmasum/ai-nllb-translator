# AI NLLB Translator — Tradutor de IA auto-hospedado

> Tradutor de IA rápido e auto-hospedado para mais de 100 idiomas, construído com FastAPI, FastText, Docker e suporte a GPU.

[← English README](../../README.md) · [Todas as traduções](README.md)

---

## ✨ Recursos

- 🌍 **Mais de 200 idiomas** — cobertura completa do NLLB-200
- ⚡ **Aceleração GPU** — CUDA + fp16 (fallback automático para CPU)
- 🧠 **Detecção de idioma** — FastText `lid.176` + Unicode
- 🔌 **Compatível com Google Translate API** — endpoints `/v2/*` e `/v3/*`
- 🔐 **Autenticação por chave de API**
- 🐳 **Implantação com um comando** — `docker-compose up`
- 📜 **Licença MIT** — código aberto

## 🚀 Início rápido

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # defina API_SECRET_KEY
./scripts/download_models.sh
docker-compose up -d
```

A API fica disponível em **http://localhost:18000** (Swagger UI em `/docs`).

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "Olá, mundo!", "target_lang": "english"}'
```

## 📜 Licença

[MIT](../../LICENSE)

---

📖 **Documentação completa (inglês):** [README.md](../../README.md)
🐛 **Relatar um bug:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **Melhorar esta tradução:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
