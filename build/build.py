#!/usr/bin/env python3
"""단가·청구 오류 감시기 — 배포용 단일 HTML 빌드.

소스: build/app.src.html (앱 코드, <!--@VENDOR@--> 자리에 라이브러리가 들어간다)
입력: vendor/xlsx.full.min.js (SheetJS 0.18.5, Apache-2.0)
      vendor/pdf.min.js + vendor/pdf.worker.min.js (pdf.js 3.11.174, Apache-2.0)
출력: index.html (GitHub Pages 배포본) / ../../mini-apps/price-leak-guard/index.html (미니앱)

엑셀·PDF 파서를 페이지 안에 넣어 두면 인터넷이 막힌 미니앱 화면에서도
같은 기능이 그대로 돈다(바깥 요청 0건). 고칠 때는 build/app.src.html 을 고치고
`python3 build/build.py` 를 다시 돌린다.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "build" / "app.src.html"
VENDOR = ROOT / "vendor"
OUT_REPO = ROOT / "index.html"
OUT_APP = ROOT.parent.parent / "mini-apps" / "price-leak-guard" / "index.html"

BLOCKS = [
    ("xlsx.full.min.js", "SheetJS 0.18.5 (Apache-2.0) — 명세서 .xlsx / .xls 읽기"),
    ("pdf.min.js", "pdf.js 3.11.174 (Apache-2.0) — 명세서 PDF 글자 추출"),
    ("pdf.worker.min.js", "pdf.js 3.11.174 worker — 같은 페이지 안에서(메인 스레드) 돌도록 함께 넣는다"),
]


def vendor_html() -> str:
    parts = []
    for name, note in BLOCKS:
        code = (VENDOR / name).read_text(encoding="utf-8")
        if "</script" in code:
            sys.exit(f"{name} 안에 </script> 가 있어 그대로 넣을 수 없습니다")
        parts.append(f"<script>\n/* {note} */\n{code}\n</script>")
    return "\n".join(parts)


def main() -> None:
    html = SRC.read_text(encoding="utf-8")
    if html.count("<!--@VENDOR@-->") != 1:
        sys.exit("build/app.src.html 에 <!--@VENDOR@--> 자리표시자가 정확히 하나 있어야 합니다")
    html = html.replace("<!--@VENDOR@-->", vendor_html())
    OUT_REPO.write_text(html, encoding="utf-8")
    size = len(html.encode("utf-8")) / 1e6
    print(f"index.html — {size:.2f} MB")
    if "--repo-only" not in sys.argv and OUT_APP.parent.is_dir():
        OUT_APP.write_text(html, encoding="utf-8")
        print(f"mini-app — {OUT_APP}")


if __name__ == "__main__":
    main()
