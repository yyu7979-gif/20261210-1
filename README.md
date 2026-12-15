# Price & Invoice Leak Guard · 단가·청구 오류 감시기

A web tool for small businesses and sellers: drop in last month's and this month's statements —
as **Excel, PDF, CSV, pasted text or a photo** — and it flags unit-price increases, math errors,
duplicate charges and item changes before you pay.

**Live:** https://yyu7979-gif.github.io/20261210-1/

## What it checks

- **Unit price changes** — same item, different unit price between the two statements.
- **Math errors** — qty × unit price ≠ billed total, down to the cent.
- **Duplicate charges** — identical lines billed twice (same date, same amount).
- **Item changes** — what appeared this month and what dropped off.

## Inputs it accepts

- **Excel `.xlsx` / `.xls`** — every sheet is read; if a workbook has several item tables you can
  switch sheets from the file chip. The sheet that parses best is picked first.
- **PDF statements** (text-based) — the text layer is rebuilt into rows and columns; a scanned
  (image-only) PDF is recognised and pointed at the paper-photo check instead.
- **CSV / TSV / TXT** — UTF-8 and EUC-KR auto-detected
- **Pasted plain text**, English invoices, Slack-pasted tables
- **Unstructured Korean messenger (KakaoTalk) text**
- **Photo of a paper statement** — table preview + manual correction
- Files can also be dragged onto the input box.

## Other features

- **KO | EN** interface
- **KRW / USD / EUR / GBP** with integer cents math — no floating-point drift
- **Local history** per vendor in IndexedDB, 3-month trend, JSON backup
- **Built-in self-test (49 checks)** — the engine runs on normal and abnormal data, Excel/PDF text
  pipelines included, and reports each check. The screen is hidden from visitors and appears only
  with `?dev=1` on the URL, so the public page stays commercial.

## Privacy

All parsing and storage happen in your browser: Excel and PDF files are opened on the device and
never uploaded. Nothing is sent anywhere unless you configure an OCR endpoint yourself.

## Run it

Open `index.html` directly, or serve the folder:

```bash
python3 -m http.server 8000
# then open http://localhost:8000
# self-check screen: http://localhost:8000/?dev=1
```

## Building

`index.html` is generated — Excel/PDF parsers are **inlined** so the page works offline and inside
the Pickle mini-app, with zero outside requests.

```
build/app.src.html        app source (<!--@VENDOR@--> marks where libraries go)
vendor/xlsx.full.min.js   SheetJS 0.18.5 (Apache-2.0)         .xlsx / .xls
vendor/pdf.min.js         pdf.js 3.11.174 (Apache-2.0)        PDF text extraction
vendor/pdf.worker.min.js  pdf.js worker, loaded on the main thread so no worker is needed
build/build.py            writes index.html (and the mini-app copy)
```

```bash
python3 build/build.py
```

Edit `build/app.src.html`, not `index.html` — the built file is overwritten.

## Notes

- Paper-photo OCR needs an external endpoint; without one, the photo screen works as a manual
  preview and entry aid.

---

문의: 이 저장소의 Issues를 이용해 주세요.
