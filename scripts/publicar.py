# -*- coding: utf-8 -*-
"""Compila index.html, quiz.html e fichas.html na pasta docs/ (pronta para GitHub Pages)."""
import datetime
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORTAL_DIR = ROOT / "portal"
DOCS_DIR = ROOT / "docs"

NAV_CSS = """<style id="soso-nav-css">
  .soso-nav-wrap { background:rgba(8,11,20,.94); border-bottom:1px solid rgba(139,92,246,.34); padding:10px 16px 0; position:sticky; top:0; z-index:900; backdrop-filter:blur(12px); }
  .soso-nav-inner { max-width:980px; margin:0 auto; display:flex; flex-direction:column; gap:8px; font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; }
  .soso-brand { color:#f8fafc; text-decoration:none; font-weight:800; font-size:1.05rem; display:inline-flex; align-items:center; gap:8px; }
  .soso-brand span { color:#a78bfa; }
  .soso-tabs { display:flex; gap:6px; }
  .soso-tab { text-decoration:none; font-size:.82rem; font-weight:700; padding:8px 14px; border-radius:10px 10px 0 0; border:1px solid rgba(148,163,184,.16); border-bottom:none; color:#94a3b8; background:rgba(14,20,36,.75); position:relative; bottom:-1px; }
  .soso-tab.active { background:linear-gradient(135deg,#7c3aed,#6d28d9); border-color:#a78bfa; color:#fff; }
</style>"""


def navbar(active):
    return (
        '<div class="soso-nav-wrap"><div class="soso-nav-inner">'
        '<a href="index.html" class="soso-brand">🧬 Centro de Estudos <span>Sosô</span></a>'
        '<nav class="soso-tabs">'
        '<a href="index.html" class="soso-tab">🏠 Início</a>'
        f'<a href="quiz.html" class="soso-tab {"active" if active=="quiz" else ""}">🎮 Quiz</a>'
        f'<a href="fichas.html" class="soso-tab {"active" if active=="fichas" else ""}">📑 Fichas</a>'
        '</nav></div></div>'
    )


def main():
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "gerar_fichas.py")], check=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "gerar_quiz.py")], check=True)

    hoje = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    idx_html = (PORTAL_DIR / "portal_template.html").read_text(encoding="utf-8")
    idx_html = idx_html.replace("__DATA_ATUALIZACAO__", hoje)
    (DOCS_DIR / "index.html").write_text(idx_html, encoding="utf-8")

    for name, act in [("quiz.html", "quiz"), ("fichas.html", "fichas")]:
        p = DOCS_DIR / name
        src = p.read_text(encoding="utf-8")
        if "</head>" in src:
            src = src.replace("</head>", NAV_CSS + "</head>", 1)
        if "<body>" in src:
            src = src.replace("<body>", "<body>" + navbar(act), 1)
        p.write_text(src, encoding="utf-8")

    for extra in ["manifest.webmanifest", "sw.js"]:
        if (PORTAL_DIR / extra).exists():
            shutil.copy2(PORTAL_DIR / extra, DOCS_DIR / extra)
    (DOCS_DIR / ".nojekyll").touch()
    print(f"[OK] Site completo gerado em {DOCS_DIR}")


if __name__ == "__main__":
    main()
