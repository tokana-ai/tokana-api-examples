# Tokana API examples | نمونه‌های اتصال به توکانا

[English](#english) · [توکانا](https://tokana.ir/) · [راهنمای اتصال](https://tokana.ir/guide/curl) · [تعرفهٔ مدل‌ها](https://tokana.ir/models)

برای فرستادن اولین پیام، یک مدل متنی با قابلیت Chat Completions انتخاب کنید. هر سه نمونه به یک پرسش کوتاه دربارهٔ توکن پاسخ می‌دهند. یکی را اجرا کنید. اجرای هر فایل یک درخواست جداگانه می‌فرستد و بسته به مدل هزینه دارد.

## راه‌اندازی

۱. از [پنل توکانا](https://tokana.ir/account?panel=keys) کلید بسازید و دسترسی آن را به مدل انتخابی بررسی کنید. [راهنمای ساخت کلید](https://tokana.ir/guide/keys)

۲. در پوشهٔ نمونه‌ها، دستورهای مناسب ترمینال خود را اجرا کنید. شناسهٔ مدل نمونه را می‌توانید با شناسهٔ مدل متنی دیگری جایگزین کنید. کلید را فقط هنگام درخواست ترمینال وارد کنید. آن را در فایل، کد فرانت یا مخزن گیت قرار ندهید.

### Bash

```bash
read -r -s -p 'Tokana API key: ' TOKANA_KEY
echo
export TOKANA_KEY
export TOKANA_MODEL='z-ai/glm-5.3-flash'
```

### PowerShell

```powershell
$secret = Read-Host "Tokana API key" -AsSecureString
$env:TOKANA_KEY = ([System.Net.NetworkCredential]::new("", $secret)).Password.Trim()
$secret.Dispose()
$env:TOKANA_MODEL = 'z-ai/glm-5.3-flash'
```

۳. یکی از نمونه‌های زیر را در همان ترمینال اجرا کنید. نیازی به نصب کتابخانهٔ جانبی نیست.

| محیط | دستور اجرا | خروجی |
| --- | --- | --- |
| Python 3.10+ | `python3 chat.py` یا در ویندوز `py -3 chat.py` | متن پاسخ |
| Node.js 20+ | `node chat.mjs` | متن پاسخ |
| Bash و curl 7.76+ | `bash chat.sh` | پاسخ کامل JSON |

هر سه نمونه به `POST https://tokana.ir/v1/chat/completions` وصل می‌شوند. سقف خروجی ۱۲۸ توکن است. در پاسخ JSON متن را از `choices[0].message.content` بخوانید. برای تخمین هزینه از [شمارش توکن](https://tokana.ir/tools/token-counter) و [ماشین‌حساب](https://tokana.ir/tools/api-cost-calculator) استفاده کنید. روش شمارش هر مدل ممکن است متفاوت باشد.

## اگر پاسخ نگرفتید

- برای خطای ۴۰۱ اعتبار کلید و فاصله‌های اضافه را بررسی کنید.
- اگر مدل پیدا نشد، شناسهٔ دقیق مدل، دسترسی کلید و پشتیبانی از Chat Completions را بررسی کنید.
- اگر ارتباط قطع شد، پیش از تکرار درخواست گزارش مصرف را ببینید. شاید درخواست اول پردازش شده باشد.
- در پایان ترمینال را ببندید یا در Bash دستور `unset TOKANA_KEY TOKANA_MODEL` و در PowerShell دستور `Remove-Item Env:TOKANA_KEY, Env:TOKANA_MODEL` را اجرا کنید.

## English

Pick a text model that supports Chat Completions in the [catalog](https://tokana.ir/models) and check your [key permissions](https://tokana.ir/guide/keys). Use the Bash or PowerShell setup above in a trusted terminal. Enter your key at the hidden prompt. Replace the sample model ID if needed.

Run **one** example from this folder. Use `python3 chat.py`, `node chat.mjs` or `bash chat.sh`. Each sends a single request asking for a one-sentence explanation of tokens in Persian. Python and Node print the reply. Bash prints the JSON response. No third-party libraries are required. Model charges may apply. Check usage before retrying after a timeout. Close the terminal when finished.

[About Tokana](https://tokana.ir/en) · [Estimate costs](https://tokana.ir/tools/api-cost-calculator) · [Support](https://tokana.ir/contact)
