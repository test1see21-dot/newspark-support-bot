# Optional free-LLM mode (OFF by default)

**FA:** ربات بدون هیچ هوش مصنوعی پولی کار می‌کند. این حالت اختیاری فقط وقتی فعال می‌شود که موتور جستجو جواب مطمئن پیدا نکند؛ سؤال + ۳ پاسخ نزدیک از سؤالات متداول به یک Cloudflare Worker رایگان فرستاده می‌شود که با کلید رایگان Gemini (متعلق به مشتری یا خودتان) جواب کوتاه می‌سازد. هیچ کلیدی در این مخزن نیست و نباید باشد.

**EN:** The bot needs no paid AI. This optional mode is used only when the retrieval engine is below the confidence threshold: the question plus the 3 closest FAQ entries are POSTed to your own free Cloudflare Worker, which calls Gemini with a free API key stored as a Worker secret. No key is shipped in this repo — never put one in `config.json` (it is public).

1. Deploy [`llm-worker.js`](llm-worker.js) as a Cloudflare Worker (free plan); add secret `GEMINI_API_KEY` and variable `ALLOWED_ORIGINS`.
2. In `config.json`: `"llm": { "enabled": true, "endpoint": "https://<name>.<account>.workers.dev" }`.
3. AI answers are labelled "AI answer (experimental)" in the chat; if the Worker fails or replies `NO_ANSWER`, the normal fallback (suggestions + contact buttons) is shown.

Caveats: free tiers have rate limits and terms that change; check Google AI Studio for the current free model name. Answers are generated, so review them for the client's domain before enabling.
