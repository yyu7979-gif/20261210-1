# Price & Invoice Leak Guard · 단가·청구 오류 감시기

A single-file web tool for small businesses and sellers: paste or upload last month's and this
month's statements, and it flags unit-price increases, duplicate charges, and total mismatches
before you pay.

**Live:** https://yyu7979-gif.github.io/20261210-1/

## What it checks

- **Unit price changes** — same item, different unit price between the two statements.
- **Duplicate charges** — identical lines billed twice (same date, same amount).
- **Total mismatches** — line items vs. the stated subtotal, tax, and grand total.
- **Tax rate** — presets for 10% / 8.25% / 20% / 0%, or enter your own.

## Inputs it accepts

- CSV, TSV, or pasted plain text
- English invoices and Slack-pasted tables
- Unstructured Korean messenger (KakaoTalk) text
- Photo of a paper statement (table preview + manual correction)

## Other features

- **KO | EN** interface
- **KRW / USD / EUR / GBP** with integer cents math — no floating-point drift
- **Local history** per vendor in IndexedDB, 3-month trend, JSON backup
- **Built-in self-test** — the engine runs on normal and abnormal data and reports each check;
  the test screen shows the results so the numbers on screen can be trusted

## Privacy

All parsing and storage happen in your browser. Statements are not uploaded to a server and
nothing is sent anywhere unless you configure an OCR endpoint yourself.

## Run it

Open `index.html` directly, or serve the folder:

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

## Notes

- The app is a single HTML file with no build step and no dependencies.
- Paper-photo OCR needs an external endpoint; without one, the photo screen works as a manual
  preview and entry aid.

---

문의: 이 저장소의 Issues를 이용해 주세요.
