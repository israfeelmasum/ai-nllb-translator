# AI NLLB Translator — 셀프 호스팅 AI 번역 서비스

> 100개 이상의 언어를 지원하는 빠른 셀프 호스팅 AI 번역 서비스. FastAPI, FastText, Docker, GPU 지원으로 구축됨.

[← English README](../../README.md) · [모든 번역](README.md)

---

## ✨ 기능

- 🌍 **200개 이상의 언어** — NLLB-200 전체 언어 커버리지
- ⚡ **GPU 가속** — CUDA + fp16 (CPU 자동 전환)
- 🧠 **언어 감지** — FastText `lid.176` + 유니코드 스크립트
- 🔌 **Google 번역 API 호환** — `/v2/*` 및 `/v3/*` 엔드포인트
- 🔐 **API 키 인증**
- 🐳 **단일 명령 배포** — `docker-compose up`
- 📜 **MIT 라이선스** — 오픈 소스

## 🚀 빠른 시작

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # API_SECRET_KEY 설정
./scripts/download_models.sh
docker-compose up -d
```

API는 **http://localhost:18000** 에서 실행됩니다 (Swagger UI: `/docs`).

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "안녕하세요, 세계!", "target_lang": "english"}'
```

## 📜 라이선스

[MIT](../../LICENSE)

---

📖 **전체 문서 (영어):** [README.md](../../README.md)
🐛 **버그 보고:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **번역 개선:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
