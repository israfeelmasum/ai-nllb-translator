# Contributing to AI NLLB Translator

Thanks for taking the time to contribute. This document is short on purpose — the goal is to make it easy for you to help.

## Quick paths

- 🐛 **Found a bug?** → [Open a bug report](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=bug_report.yml)
- ✨ **Have an idea?** → [Open a feature request](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=feature_request.yml)
- 🌍 **Bad translation in your language?** → [File a translation fix](https://github.com/israfeelmasum/ai-nllb-translator/issues/new?template=translation_fix.yml)
- 💬 **Want to discuss?** → [GitHub Discussions](https://github.com/israfeelmasum/ai-nllb-translator/discussions)

## Code contributions

1. **Fork** the repo and create a branch:
   ```bash
   git checkout -b feat/short-description
   ```
2. **Make your change.** Keep PRs focused — one feature/fix per PR.
3. **Test locally:**
   ```bash
   cp .env.example .env   # set API_SECRET_KEY
   docker-compose up --build
   curl -X POST http://localhost:18000/translate \
     -H "X-API-Key: $API_SECRET_KEY" \
     -d '{"text":"hello","target_lang":"french"}'
   ```
4. **Commit** with a clear message:
   ```
   feat: add batch translation endpoint
   fix: handle empty input in /detect-language
   docs: clarify CUDA setup on WSL2
   ```
5. **Open a PR** using the template. Link any related issues.

## Style guidelines

- **Python:** PEP 8, type hints on new code, async-first.
- **Docker:** keep images slim; pin major versions only.
- **Docs:** prefer concrete examples over abstract descriptions.
- **No secrets** — never commit `.env`, API keys, certificates, or model weights.

## Improving translations

The `docs/translations/*.md` files are AI-generated from the canonical English `README.md`. Native speakers fixing awkward phrasing is one of the most valuable contributions you can make.

- Fix what's wrong, leave the rest alone.
- Keep the section structure identical to `README.md` so cross-language navigation stays consistent.
- One PR per language is fine; bundled PRs are also welcome.

## Code of Conduct

Be respectful. Assume good faith. Help others learn. We follow the [Contributor Covenant](https://www.contributor-covenant.org/version/2/1/code_of_conduct/).

## License

By contributing, you agree that your contributions will be licensed under the [MIT License](LICENSE).
