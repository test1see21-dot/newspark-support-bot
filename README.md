# New Spark Support Bot · چت‌بات پشتیبانی نیو اسپارک

**Always-online, zero-cost customer-support chatbot for any website — Persian & English, RTL, one-line embed.**
**چت‌بات پشتیبانی همیشه آنلاین و بدون هزینه برای هر سایتی — فارسی و انگلیسی، راست‌به‌چپ، نصب با یک خط کد.**

- 🔴 Live demo / دمو: https://test1see21-dot.github.io/newspark-support-bot/ (English: `?lang=en`)
- 🔐 **Manager panel / پنل مدیریت (login):** https://test1see21-dot.github.io/newspark-support-bot/manager.html — clients, licenses, per-client FAQ & appearance, saves straight to GitHub
- 📋 Client subscription status / وضعیت اشتراک مشتری: https://test1see21-dot.github.io/newspark-support-bot/client-status.html
- 🛠 FAQ admin (legacy, offline) / پنل قدیمی سؤالات: https://test1see21-dot.github.io/newspark-support-bot/admin.html
- 🔑 License tool (legacy) / ابزار لایسنس قدیمی: https://test1see21-dot.github.io/newspark-support-bot/license-tool.html
- 💤 Inactive-license preview / نمایش حالت غیرفعال: https://test1see21-dot.github.io/newspark-support-bot/demo-inactive.html

> ⚠️ The shop, prices and policies in the demo and in `kb.json` are a **SAMPLE** (fictional store). Replace them with the client's real FAQ before go-live.
> ⚠️ فروشگاه، قیمت‌ها و قوانین داخل دمو و `kb.json` **نمونه و فرضی** هستند و باید قبل از تحویل با سؤالات واقعی مشتری جایگزین شوند.

| FA conversation | EN (desktop) | Mobile | License inactive |
|---|---|---|---|
| ![fa](docs/screenshots/fa-answers.png) | ![en](docs/screenshots/en-desktop.png) | ![mobile](docs/screenshots/fa-mobile.png) | ![inactive](docs/screenshots/inactive.png) |

---

## فارسی

### این محصول چیست؟
- **همیشه آنلاین با هزینه صفر:** سایت کاملاً استاتیک روی GitHub Pages است؛ هیچ سروری وجود ندارد که خاموش شود یا هزینه ماهانه داشته باشد.
- **بدون هوش مصنوعی پولی:** پاسخ‌ها در مرورگر بازدیدکننده با یک موتور جستجوی متنی (BM25 + شباهت حرفی + غلط‌یابی + مترادف‌های فارسی/انگلیسی + کلمات کلیدی) از روی فایل سؤالات متداول پیدا می‌شوند.
- **فارسی‌فهم:** یکسان‌سازی «ي/ك» عربی به «ی/ک»، حذف اعراب و نیم‌فاصله، تبدیل اعداد فارسی/عربی، ریشه‌یابی ساده (می‌/ها/ام/…) و تحمل غلط تایپی («ارصال» = «ارسال»).
- **وقتی مطمئن نیست:** ۲ تا ۳ پیشنهاد «منظورتان این بود؟» و سپس دکمه‌های تماس (تلفن، واتساپ، ایمیل، تلگرام — قابل تنظیم).
- **ویجت قابل نصب روی هر سایت** (وردپرس، HTML، فروشگاه‌ساز…) با فونت وزیرمتن، نشانگر «در حال نوشتن»، دکمه‌های سریع، حالت موبایل تمام‌صفحه و حفظ گفتگو در همان تب (sessionStorage).
- **کنترل اشتراک:** هر مشتری یک کلید لایسنس دارد که به دامنه و تاریخ انقضا محدود است.

### نصب روی سایت مشتری
این خط را قبل از `</body>` قرار دهید:
```html
<script src="https://test1see21-dot.github.io/newspark-support-bot/widget.js" data-license="NS-XXXX-XXXX-XXXX" defer></script>
```
- **وردپرس:** افزونه رایگان «WPCode» یا «Insert Headers and Footers» ← بخش Footer ← کد بالا را Paste و ذخیره کنید. (یا در قالب، فایل `footer.php` قبل از `</body>`.)
- ویژگی‌های اختیاری: `data-lang="fa|en|auto"`، `data-position="right|left"`، `data-open="true"` (باز شدن خودکار).
- کنترل با جاوااسکریپت: `NewSparkBot.open()`، `NewSparkBot.ask("هزینه ارسال")`، `NewSparkBot.setLang("en")`.

### ویرایش سؤالات (Knowledge Base)
1. `admin.html` را باز کنید. سؤال‌ها را اضافه/ویرایش کنید، یا از تب «ورود از اکسل/CSV» ستون‌های اکسل را Paste کنید (ستون‌ها: `id, category, questions, answer_fa, answer_en, keywords` — چند حالت سؤال را با `|` جدا کنید؛ بدون سطر عنوان: ستون اول سؤال، ستون دوم پاسخ).
2. در تب «تست پاسخ» سؤال‌ها را مثل مشتری امتحان کنید (امتیاز اطمینان و آستانه نمایش داده می‌شود).
3. از تب «خروجی» فایل `kb.json` را دانلود کنید و در مخزن GitHub جایگزین کنید (Add file ← Upload files ← Commit). حدود ۱ تا ۱۰ دقیقه بعد روی سایت فعال است.
- نکته: هرچه حالت‌های مختلف سؤال بیشتری بنویسید (محاوره‌ای، رسمی، انگلیسی) دقت بالاتر می‌رود.
- پاسخ‌ها از `**پررنگ**`، لینک `[متن](https://...)` و خط جدید پشتیبانی می‌کنند. `"showContacts": true` دکمه‌های تماس را زیر پاسخ نشان می‌دهد.
- ظاهر (نام ربات، پیام خوشامد، رنگ‌ها، لوگو، زبان، دکمه‌های سریع، اطلاعات تماس، آستانه اطمینان) در `config.json` است و از تب «تنظیمات ظاهر» در پنل هم قابل ویرایش است.

### پنل مدیریت امن (manager.html)
- ورود با نام کاربری و رمز. در مخزن فقط **هش PBKDF2-SHA256** رمز (`auth.json`) و **توکن GitHub رمزگذاری‌شده با AES-256-GCM** (کلید از رمز عبور) ذخیره می‌شود؛ هیچ رمز یا توکن خوانا در مخزن نیست.
- ذخیره مستقیم در مخزن با GitHub API (توکن شخصی خود مالک، فقط یک بار وارد می‌شود). حالت آفلاین: فایل‌های تغییرکرده دانلود (ZIP) و دستی آپلود می‌شوند.
- مشتری‌ها: افزودن (ساخت خودکار کلید + پوشه `clients/<slug>/`)، تمدید، تغییر پلن، لغو/فعال‌سازی، حذف، کد نصب، سؤال‌ها، ورود از اکسل، تست، ظاهر و دکمه‌های تماس، رمز صفحه وضعیت مشتری.

### صدور / لغو / تمدید لایسنس
فایل `licenses.json` در همین مخزن منبع اصلی است:
```json
{ "key": "NS-AB12-CD34-EF56", "client": "نام مشتری", "allowed_domains": ["shop.com", "www.shop.com"],
  "plan": "monthly", "expires": "2027-01-31T23:59:59+03:30", "active": true }
```
- **صدور:** `license-tool.html` ← نام مشتری و دامنه‌ها ← «ساخت کلید» ← دانلود `licenses.json` ← جایگزینی در مخزن. یا: `python3 tools/license.py new --client "..." --domains shop.com,www.shop.com --plan monthly --days 31`
- **لغو فوری:** `"active": false` (یا `python3 tools/license.py revoke KEY`).
- **تمدید:** تاریخ `expires` را جلو ببرید (یا `python3 tools/license.py extend KEY --days 30`).
- پلن‌ها: `trial` (آزمایشی)، `monthly` (ماهانه)، `permanent` (دائمی؛ تاریخ انقضا نادیده گرفته می‌شود). زیردامنه‌ها: `*.shop.com`.
- تغییرات حداکثر ~۱۵ دقیقه بعد اعمال می‌شود (کش ۱۰ دقیقه‌ای GitHub Pages + کش ۵ دقیقه‌ای ویجت). اگر اینترنت قطع باشد، آخرین بررسی موفق تا ۷۲ ساعت معتبر می‌ماند (هرگز بعد از تاریخ انقضا).
- اگر لایسنس نامعتبر/منقضی باشد، به‌جای ربات یک پیام مؤدبانه «سرویس موقتاً غیرفعال است، با نیو اسپارک تماس بگیرید» نمایش داده می‌شود.
- **کلید دمو:** `NS-AWEU-CK4C-YRE4` — آزمایشی ۷ روزه (تا ۱۹ دسامبر ۲۰۲۶ / ۲۸ آذر ۱۴۰۵) فقط برای `localhost`، `127.0.0.1` و `test1see21-dot.github.io`.

> **صادقانه:** کنترل لایسنس سمت مرورگر یک «مانع» است، نه قفل شکست‌ناپذیر. کد `widget.js` فشرده و مبهم‌سازی شده، اما یک برنامه‌نویس حرفه‌ای می‌تواند فایل را کپی کند، بررسی را حذف کند و روی هاست خودش بگذارد. برای اکثر مشتری‌ها کافی است؛ پشتوانه اصلی، قرارداد و این است که سؤالات و به‌روزرسانی‌ها از سمت شما مدیریت می‌شوند.

### چند مشتری روی یک مخزن
برای هر مشتری یک پوشه بسازید: `clients/<نام>/kb.json` و `clients/<نام>/config.json`، و در لایسنس او اضافه کنید: `"kb": "clients/<نام>/kb.json", "config": "clients/<نام>/config.json"`. کد نصب همان یک خط است و ویجت فایل‌های همان مشتری را بارگذاری می‌کند.

### مراحل تحویل به مشتری
1. سؤالات متداول، قیمت‌ها، قوانین ارسال/مرجوعی، ساعات کاری و راه‌های تماس را از مشتری بگیرید (اکسل کافی است).
2. در `admin.html` وارد کنید، با ۲۰ تا ۳۰ سؤال واقعی تست کنید، `kb.json` را خروجی بگیرید.
3. `config.json`: نام ربات، رنگ برند، لوگو (`assets/`)، پیام خوشامد، دکمه‌های سریع و تلفن/واتساپ/ایمیل/تلگرام مشتری.
4. در `license-tool.html` برای دامنه مشتری لایسنس بسازید و `licenses.json` را commit کنید.
5. کد نصب را برای مشتری بفرستید (یا خودتان در وردپرس او قرار دهید) و روی موبایل و دسکتاپ چک کنید.
6. برای تمدید ماهانه، تاریخ `expires` را جلو ببرید؛ در صورت عدم پرداخت `active: false`.

### هوش مصنوعی رایگان (اختیاری — پیش‌فرض خاموش)
راهنما: [`docs/free-llm-mode.md`](docs/free-llm-mode.md) — با کلید رایگان Gemini خود مشتری از طریق Cloudflare Worker. هیچ کلیدی در مخزن نیست.

---

## English

### What it is
- **Always online, $0:** a pure static site on GitHub Pages — no server to go down, no monthly bill.
- **No paid AI:** answers are retrieved in the visitor's browser from the FAQ file with a search engine (BM25 + character-trigram similarity + typo-tolerant fuzzy matching + FA/EN synonym groups + weighted keywords) and a confidence threshold.
- **Persian-aware normalization:** Arabic ي/ك → ی/ک, diacritics and ZWNJ removed, Persian/Arabic digits → 0-9, light stemming, typo tolerance.
- **Below the threshold:** 2–3 "Did you mean…?" suggestions, then contact buttons (phone / WhatsApp / email / Telegram, configurable). Broad one-word queries ("shipping") get a pick-list instead of a guess.
- **Embeddable widget** for WordPress, plain HTML or any site builder: Shadow-DOM isolated styles, Vazirmatn font, typing indicator, quick replies, full-screen on mobile, conversation kept in `sessionStorage`.
- **Subscription control** per client: key + allowed domains + plan + expiry.

### Embed
```html
<script src="https://test1see21-dot.github.io/newspark-support-bot/widget.js" data-license="NS-XXXX-XXXX-XXXX" defer></script>
```
Put it before `</body>`. WordPress: free plugin "WPCode" / "Insert Headers and Footers" → Footer. Options: `data-lang="fa|en|auto"`, `data-position="right|left"`, `data-open="true"`. JS API: `NewSparkBot.open()`, `.close()`, `.ask(text)`, `.setLang('fa'|'en')`, `.reset()`, `.status()`.

### Edit the knowledge base
1. Open `admin.html` → add/edit entries, or paste cells from Excel/Google Sheets (columns `id, category, questions, answer_fa, answer_en, keywords`; separate question variants with `|`; without a header row: column 1 = question, column 2 = answer). CSV/TSV/JSON files are accepted too.
2. Test real customer questions in the **Test** tab (confidence vs threshold, batch test with `query => expected_id`).
3. **Export** `kb.json` and replace it in the repo (GitHub → Add file → Upload → Commit). Live in ~1–10 minutes.
- Answers support `**bold**`, `[text](https://…)` links and line breaks; `"showContacts": true` adds contact buttons under an answer.
- Look & feel (bot name, greeting, colors, logo, language `fa|en|auto`, RTL, quick replies, contacts, threshold, extra synonym groups) lives in `config.json` (also editable in the admin **Config** tab).

### Secure manager panel (manager.html)
- Username + password login. The repo holds only a **PBKDF2-SHA256 hash** (`auth.json`) and the owner's GitHub token **encrypted with AES-256-GCM** (key derived from the password). No plaintext secrets.
- Writes go straight to the repo through the GitHub contents API; offline mode downloads the changed files (ZIP) for manual upload.
- Clients: add (auto key + `clients/<slug>/` files), extend, change plan, revoke/reactivate, delete, embed snippet, per-client FAQ editor, Excel/CSV import, test box, appearance & contact buttons, client status-page password.

### Issue / revoke / extend a license
`licenses.json` (in this repo) is the source of truth. Entry: `{key, client, allowed_domains, plan: trial|monthly|permanent, expires (ISO 8601), active}`.
- **Issue:** `license-tool.html` → client + domains → Generate → download `licenses.json` → commit. CLI: `python3 tools/license.py new --client "…" --domains shop.com,www.shop.com --plan monthly --days 31`.
- **Revoke:** set `"active": false` (`tools/license.py revoke KEY`). **Extend:** move `expires` forward (`tools/license.py extend KEY --days 30`).
- `permanent` ignores `expires`; `*.shop.com` matches subdomains; `www.` is ignored.
- Propagation: up to ~15 min (GitHub Pages 10-min cache + 5-min widget cache). If the license file can't be fetched, the last successful check stays valid for 72 h (never beyond expiry).
- Invalid / expired / revoked → a polite "Service temporarily inactive — please contact New Spark" panel instead of the bot.
- **Demo key:** `NS-AWEU-CK4C-YRE4` — 7-day trial (expires 2026-12-19 23:59 Tehran time), valid only on `localhost`, `127.0.0.1` and `test1see21-dot.github.io`.

> **Honest note:** client-side licensing *deters* casual reuse but is **not unbreakable**. `widget.js` is minified and obfuscated, yet a determined developer could copy it, strip the check and self-host it. The real leverage is the contract and the fact that you maintain the FAQ, updates and support.

### Several clients from one repo
Create `clients/<name>/kb.json` + `clients/<name>/config.json` and add `"kb": "clients/<name>/kb.json", "config": "clients/<name>/config.json"` to that client's license entry. Same one-line embed; the widget loads that client's files.

### Client handover checklist
1. Collect the client's FAQ, prices, shipping/returns policy, hours and contact channels (a spreadsheet is fine).
2. Import in `admin.html`, test 20–30 real questions, export `kb.json`.
3. Edit `config.json`: bot name, brand colors, logo (`assets/`), greeting, quick replies, phone/WhatsApp/email/Telegram.
4. Issue a license for the client's domain(s) and commit `licenses.json`.
5. Send the embed line (or install it in their WordPress) and check desktop + mobile.
6. Monthly: extend `expires` on payment; set `active: false` if unpaid.

### Optional free-LLM mode (OFF by default)
See [`docs/free-llm-mode.md`](docs/free-llm-mode.md): the client's own free Gemini key behind a Cloudflare Worker proxy. No key is shipped here.

### Files
| File | Purpose |
|---|---|
| `widget.js` | The embeddable widget (engine bundled, minified + obfuscated build) |
| `engine.min.js` | Retrieval engine used by `admin.html` |
| `kb.json` | Knowledge base (SAMPLE) |
| `config.json` | Bot appearance, language, contacts, quick replies |
| `licenses.json` | Client licenses (key, domains, plan, expiry, active) |
| `index.html` | Demo on a fictional shop |
| `admin.html` | Static FAQ editor / importer / tester / exporter |
| `license-tool.html`, `tools/license.py` | Generate keys, revoke, extend |
| `demo-inactive.html` | Shows what an unlicensed site sees |
| `docs/` | Free-LLM mode guide + Worker example, screenshots |

Engine tests (run on the readable source before each build): 46/46 top-1 on the main FA/EN query set (typos, Arabic letters, Persian digits), 24/24 on a second set, 5/5 out-of-scope questions correctly not answered, 7/7 license-logic checks in a headless browser.

© 2026 New Spark — All rights reserved. Vazirmatn font under SIL OFL 1.1.
