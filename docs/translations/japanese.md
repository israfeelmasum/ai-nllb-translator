# AI NLLB Translator — セルフホスト型AI翻訳サービス

> 100以上の言語に対応した、高速なセルフホスト型AI翻訳サービス。FastAPI、FastText、Docker、GPUサポートで構築。

[← English README](../../README.md) · [すべての翻訳](README.md)

---

## ✨ 特徴

- 🌍 **200以上の言語** — NLLB-200の全言語をカバー
- ⚡ **GPUアクセラレーション** — CUDA + fp16(CPUへの自動フォールバック)
- 🧠 **言語検出** — FastText `lid.176` + Unicodeスクリプト
- 🔌 **Google翻訳API互換** — `/v2/*` および `/v3/*` エンドポイント
- 🔐 **APIキー認証**
- 🐳 **ワンコマンドデプロイ** — `docker-compose up`
- 📜 **MITライセンス** — オープンソース

## 🚀 クイックスタート

```bash
git clone https://github.com/israfeelmasum/ai-nllb-translator.git
cd ai-nllb-translator
cp .env.example .env       # API_SECRET_KEY を設定
./scripts/download_models.sh
docker-compose up -d
```

APIは **http://localhost:18000** で利用可能(Swagger UI: `/docs`)。

```bash
curl -X POST http://localhost:18000/translate \
  -H "X-API-Key: $API_SECRET_KEY" \
  -d '{"text": "こんにちは、世界!", "target_lang": "english"}'
```

## 📜 ライセンス

[MIT](../../LICENSE)

---

📖 **完全なドキュメント(英語):** [README.md](../../README.md)
🐛 **バグ報告:** [Issues](https://github.com/israfeelmasum/ai-nllb-translator/issues/new/choose)
🌍 **この翻訳を改善:** [Translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
