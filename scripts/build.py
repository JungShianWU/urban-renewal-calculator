"""把 src/page.html 包成可以直接雙擊開啟的完整 HTML，輸出到 dist/都更試算.html。"""
from pathlib import Path

root = Path(__file__).resolve().parent.parent
body = (root / "src" / "page.html").read_text(encoding="utf-8")
head = (
    "<!doctype html>\n<html lang=\"zh-Hant\">\n<head>\n<meta charset=\"utf-8\">\n"
    "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1,viewport-fit=cover\">\n"
    "<style>:root{box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);"
    "padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}"
    "[hidden]{display:none!important}</style>\n</head>\n<body>\n"
)
out = root / "dist" / "都更試算.html"
out.parent.mkdir(exist_ok=True)
out.write_text(head + body.rstrip() + "\n</body>\n</html>\n", encoding="utf-8")
print("built", out.relative_to(root), out.stat().st_size, "bytes")
