# Price & Invoice Leak Guard · 단가·청구 오류 감시기

A web tool for small businesses and sellers: drop in **this month's statement alone** — or both
this month's and last month's — as **Excel, PDF, CSV, pasted text or a photo**, and it flags
math errors and duplicate charges at once, then unit-price increases and item changes when you add
last month's statement, before you pay.

**Live:** https://yyu7979-gif.github.io/20261210-1/

## What it checks

- **Math errors** — qty × unit price ≠ billed total, down to the cent. *(this month alone)*
- **Duplicate charges** — identical lines billed twice (same date, same amount). *(this month alone)*
- **Unit price changes** — same item, different unit price between the two statements. *(last month added)*
- **Item changes** — what appeared this month and what dropped off. *(last month added)*

## The two checks

The input card leads with **"이번 달만 먼저 검사" (this month only)** — the first visitor needs one
statement, nothing else. Switch to **"지난달과 비교" (compare with last month)** to reveal the
last-month box; the report then adds price hikes and item changes. The report itself offers the
same next step ("지난달 명세도 넣어 단가 인상까지 보기"), and loading a saved vendor baseline
switches the mode for you.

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

## Report export & feedback

- **CSV export** — the audit report as a CSV file (UTF-8 with BOM, so Excel opens Korean properly):
  summary block, then one row per finding with item, qty, unit price, billed total, amount and note.
  Where downloads are unavailable (app webviews), the CSV text is copied to the clipboard instead,
  and where the clipboard is blocked too it is shown in a selectable box to copy by hand.
- **Print / PDF** — a dedicated print stylesheet prints only the report: header with month, vendor,
  currency, basis and amount caught, the KPIs, findings, and a "calculated on this device" footer.
  Everything else (inputs, samples, pricing, dev screen) is dropped.
- **"인식이 잘 안 되나요? 양식 제보"** — sits at the bottom of the report and appears under the input
  when a file could not be read. It copies a diagnostic note (version, language, currency, file name,
  what the screen said) — item names and amounts are left out — and can open a GitHub issue with it,
  or a Pickle prompt for a one-minute reply. If the device blocks copying, the note is shown in a
  selectable box instead of failing silently.

## Other features

- **KO | EN** interface; only the samples for the current language are shown (KO 3 / EN 3)
- **KRW / USD / EUR / GBP** with integer cents math — no floating-point drift
- **Local history** per vendor in IndexedDB, 3-month trend, JSON backup
- **Built-in self-test (49 checks)** — the engine runs on normal and abnormal data, Excel/PDF text
  pipelines included, and reports each check. The screen is **not in the page at all**; it is mounted
  only when the URL carries `?dev=1`, so the public page keeps no developer UI.

## Privacy

All parsing and storage happen in your browser: Excel and PDF files are opened on the device and
never uploaded. Nothing is sent anywhere unless you open **advanced settings** under the paper-photo
card and connect a recognition server yourself — that panel is not built until you press the link.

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

## Version

- **v1.2** — this-month-first flow, report CSV + print/PDF, format-report route, no developer UI in
  the public page, language-matched samples.
- v1.1 — Excel/PDF upload, dev self-check behind `?dev=1`, commercial pass.
- v1.0 — first release.

## Notes

- Paper-photo OCR needs an external recognition server (advanced settings); without one, the photo
  screen works as a manual preview and entry aid.

---

문의: 이 저장소의 Issues를 이용해 주세요. (버그·명세서 양식 제보 모두 Issues로 받습니다.)
