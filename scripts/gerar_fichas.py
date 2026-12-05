# -*- coding: utf-8 -*-
"""Gera portal/fichas.html a partir de todos os arquivos materias/docs/dicas/*_DICAS.md."""
import json
import re
import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DICAS_DIR = ROOT / "materias" / "docs" / "dicas"
OUT_PORTAL = ROOT / "portal" / "fichas.html"
OUT_DOCS = ROOT / "docs" / "fichas.html"

PALETTE = ["#2dd4bf", "#818cf8", "#c084fc", "#60a5fa", "#a78bfa"]


def parse_dicas(path: Path):
    txt = path.read_text(encoding="utf-8")
    parts = re.split(r"(?m)^## (.+)$", txt)
    topics = []
    for i in range(1, len(parts), 2):
        title = parts[i].strip()
        body = parts[i + 1]
        items = [ln.strip()[2:].strip() for ln in body.splitlines() if ln.strip().startswith("- ")]
        if items:
            topics.append({"t": title, "d": items})
    return topics


def build():
    disciplinas = []
    files = sorted(DICAS_DIR.glob("*_DICAS.md"))
    for idx, f in enumerate(files):
        slug = f.stem.replace("_DICAS", "").lower()
        nome = f.stem.replace("_DICAS", "").replace("_", " ")
        topics = parse_dicas(f)
        disciplinas.append({
            "slug": slug,
            "nome": nome,
            "color": PALETTE[idx % len(PALETTE)],
            "topics": topics,
        })

    data_json = json.dumps(disciplinas, ensure_ascii=False)
    hoje = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <title>Fichas de Revisão — Centro de Estudos Sosô</title>
  <style>
    :root {{
      --bg: #080b14; --surface: #0e1424; --card: #12192b; --border: rgba(148,163,184,0.16);
      --text: #f8fafc; --muted: #94a3b8; --purple: #7c3aed; --purple-l: #a78bfa;
    }}
    [data-theme="light"] {{
      --bg: #f8fafc; --surface: #ffffff; --card: #f1f5f9; --border: #cbd5e1;
      --text: #0f172a; --muted: #475569;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ background: var(--bg); color: var(--text); font-family: -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; min-height: 100vh; display: flex; flex-direction: column; }}
    .container {{ max-width: 980px; width: 100%; margin: 0 auto; padding: 20px 16px 40px; flex: 1; }}
    .top-head {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 12px; margin-bottom: 22px; }}
    h1 {{ font-size: clamp(1.5rem, 3.6vw, 2rem); font-weight: 800; }}
    h1 span {{ color: var(--purple-l); }}
    .sub {{ color: var(--muted); font-size: 0.9rem; }}
    .search {{ padding: 10px 14px; border-radius: 10px; border: 1px solid var(--border); background: var(--surface); color: var(--text); min-width: 240px; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 16px; }}
    .card {{
      background: var(--card); border: 1px solid var(--border); border-radius: 16px; padding: 18px;
      cursor: pointer; display: flex; flex-direction: column; justify-content: space-between; gap: 14px;
      border-top: 2px solid var(--c, #a78bfa); transition: transform .18s;
    }}
    .card:hover {{ transform: translateY(-2px); border-color: var(--purple-l); }}
    .btn {{ padding: 9px 14px; border-radius: 10px; background: rgba(124,58,237,.16); border: 1px solid rgba(167,139,250,.35); color: #ede9fe; font-weight: 700; text-align: center; font-size: .85rem; }}
    .topic-box {{ background: var(--card); border: 1px solid var(--border); border-radius: 16px; padding: 20px; margin-bottom: 14px; }}
    .dica-item {{ padding: 10px 12px; border-radius: 10px; background: rgba(8,11,20,.45); border: 1px solid var(--border); margin-top: 8px; font-size: .92rem; line-height: 1.55; }}
    [data-theme="light"] .dica-item {{ background: #ffffff; }}
    .badge {{ display: inline-block; font-size: .72rem; font-weight: 800; padding: 2px 7px; border-radius: 6px; margin-right: 6px; background: rgba(245,158,11,.16); color: #fbbf24; }}
    .badge.mem {{ background: rgba(45,212,191,.16); color: #2dd4bf; }}
    .empty {{ text-align: center; padding: 38px 18px; border: 1px dashed var(--border); border-radius: 16px; color: var(--muted); }}
    footer {{ text-align: center; font-size: .8rem; color: var(--muted); padding: 18px; border-top: 1px solid var(--border); }}
  </style>
</head>
<body>
  <div class="container" id="app">
    <div id="hubView">
      <div class="top-head">
        <div>
          <h1>Fichas de <span>Revisão</span></h1>
          <p class="sub">Dicas e frases de memorização da área biológica.</p>
        </div>
        <div style="display:flex;gap:8px;align-items:center;">
          <input class="search" id="searchInp" type="search" placeholder="🔍 Filtrar matéria..." oninput="renderHub()">
          <button class="btn" type="button" onclick="toggleTheme()" style="cursor:pointer;">🌓</button>
        </div>
      </div>
      <div class="grid" id="hubGrid"></div>
    </div>
    <div id="discView" style="display:none;">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;gap:10px;flex-wrap:wrap;">
        <button class="btn" type="button" onclick="backHub()" style="cursor:pointer;">← Voltar às Matérias</button>
        <h2 id="discTitle"></h2>
      </div>
      <div id="topicsList"></div>
    </div>
  </div>
  <footer>📅 Última atualização: <strong>{hoje}</strong></footer>
  <script>
    const DATA = {data_json};
    function toggleTheme() {{
      const cur = document.documentElement.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
      document.documentElement.setAttribute('data-theme', cur);
    }}
    function esc(s) {{ return String(s).replace(/[&<>"']/g, m => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[m])); }}
    function renderHub() {{
      const q = (document.getElementById('searchInp').value || '').toLowerCase();
      const grid = document.getElementById('hubGrid');
      const list = DATA.filter(d => d.nome.toLowerCase().includes(q));
      if (!list.length) {{
        grid.innerHTML = '<div class="empty" style="grid-column:1/-1;">Nenhuma ficha encontrada ainda.</div>';
        return;
      }}
      grid.innerHTML = list.map((d, idx) => {{
        const totDicas = d.topics.reduce((a, t) => a + t.d.length, 0);
        return `
          <div class="card" style="--c:${{d.color}}" onclick="openDisc(${{idx}})">
            <div>
              <h2 style="font-size:1.1rem;margin-bottom:6px;">🧬 ${{esc(d.nome)}}</h2>
              <p style="font-size:.82rem;color:var(--muted);">📑 ${{d.topics.length}} assuntos · 💡 ${{totDicas}} dicas</p>
            </div>
            <div class="btn">Abrir Fichas →</div>
          </div>`;
      }}).join('');
    }}
    function openDisc(idx) {{
      const d = DATA[idx];
      document.getElementById('hubView').style.display = 'none';
      document.getElementById('discView').style.display = 'block';
      document.getElementById('discTitle').textContent = d.nome;
      const box = document.getElementById('topicsList');
      if (!d.topics.length) {{
        box.innerHTML = '<div class="empty">Esta disciplina ainda está vazia. Adicione seções <code>## Assunto</code> e itens <code>- [Regra] ...</code> no arquivo <code>_DICAS.md</code> correspondente.</div>';
        return;
      }}
      box.innerHTML = d.topics.map(t => `
        <div class="topic-box">
          <h3 style="margin-bottom:8px;">${{esc(t.t)}}</h3>
          ${{t.d.map(item => {{
            const m = item.match(/^\[([^\]]+)\]\s*(.*)$/);
            if (m) {{
              const isMem = m[1].toLowerCase().includes('memoriz');
              return `<div class="dica-item"><span class="badge ${{isMem ? 'mem' : ''}}">${{esc(m[1])}}</span>${{esc(m[2])}}</div>`;
            }}
            return `<div class="dica-item">${{esc(item)}}</div>`;
          }}).join('')}}
        </div>`).join('');
    }}
    function backHub() {{
      document.getElementById('discView').style.display = 'none';
      document.getElementById('hubView').style.display = 'block';
    }}
    renderHub();
  </script>
</body>
</html>"""

    OUT_PORTAL.write_text(html, encoding="utf-8")
    OUT_DOCS.parent.mkdir(parents=True, exist_ok=True)
    OUT_DOCS.write_text(html, encoding="utf-8")
    print(f"[OK] Fichas geradas ({len(disciplinas)} disciplinas) -> {OUT_DOCS}")


if __name__ == "__main__":
    build()
