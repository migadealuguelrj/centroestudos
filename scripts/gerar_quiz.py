# -*- coding: utf-8 -*-
"""Gera portal/quiz.html e JSONs de treino a partir do Banco_de_Questões.md."""
import json
import re
import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANCO_FILE = ROOT / "materias" / "docs" / "Questões" / "Banco_de_Questões.md"
OUT_DATA_PORTAL = ROOT / "portal" / "data"
OUT_DATA_DOCS = ROOT / "docs" / "data"
OUT_QUIZ_PORTAL = ROOT / "portal" / "quiz.html"
OUT_QUIZ_DOCS = ROOT / "docs" / "quiz.html"


def parse_banco():
    if not BANCO_FILE.exists():
        return []
    txt = BANCO_FILE.read_text(encoding="utf-8")
    sec_splits = re.split(r"(?m)^## (.+)$", txt)
    questoes = []
    for i in range(1, len(sec_splits), 2):
        disciplina = sec_splits[i].strip()
        body = sec_splits[i + 1]
        blocks = re.split(r"(?m)^(?=#### Q\d+)", body)
        for b in blocks:
            b = b.strip()
            if not b.startswith("#### Q"):
                continue
            hm = re.match(r"^#### (Q\d+)\s*[—-]\s*(.+)", b)
            qid = hm.group(1) if hm else "Q0"
            assunto = hm.group(2).strip() if hm else disciplina
            enun_m = re.search(r"\*\*Enunciado:\*\*\s*(.+?)(?=\n-\s*\*\*[A-E]\)\*\*|\n\*\*Gabarito)", b, re.S)
            enun = enun_m.group(1).strip() if enun_m else ""
            alts = {}
            for am in re.finditer(r"(?m)^-\s*\*\*([A-E])\)\*\*\s*(.+)$", b):
                alts[am.group(1)] = am.group(2).strip()
            gab_m = re.search(r"\*\*Gabarito Oficial:\*\*\s*([A-E])", b)
            gab = gab_m.group(1) if gab_m else ""
            com_m = re.search(r"\*\*Comentário/Resolução:\*\*\s*(.+)$", b, re.S)
            expl = com_m.group(1).strip() if com_m else ""
            if enun and alts and gab:
                questoes.append({
                    "id": qid,
                    "disciplina": disciplina,
                    "assunto": assunto,
                    "enunciado": enun,
                    "alternativas": alts,
                    "gabarito": gab,
                    "explicacao": expl,
                })
    return questoes


def build():
    questoes = parse_banco()
    OUT_DATA_PORTAL.mkdir(parents=True, exist_ok=True)
    OUT_DATA_DOCS.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(questoes, ensure_ascii=False, indent=2)
    (OUT_DATA_PORTAL / "banco_questoes.json").write_text(payload, encoding="utf-8")
    (OUT_DATA_DOCS / "banco_questoes.json").write_text(payload, encoding="utf-8")

    hoje = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <title>Quiz de Biologia — Centro de Estudos Sosô</title>
  <style>
    :root {{ --bg:#080b14; --surface:#0e1424; --card:#12192b; --border:rgba(148,163,184,0.16); --text:#f8fafc; --muted:#94a3b8; --purple:#7c3aed; --purple-l:#a78bfa; --ok:#34d399; --err:#f87171; }}
    * {{ box-sizing:border-box; margin:0; padding:0; }}
    body {{ background:var(--bg); color:var(--text); font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; min-height:100vh; display:flex; flex-direction:column; }}
    .container {{ max-width:920px; width:100%; margin:0 auto; padding:20px 16px 40px; flex:1; }}
    h1 {{ font-size:clamp(1.5rem,3.6vw,2rem); font-weight:800; margin-bottom:4px; }}
    h1 span {{ color:var(--purple-l); }}
    .sub {{ color:var(--muted); font-size:.9rem; margin-bottom:20px; }}
    .card {{ background:var(--card); border:1px solid var(--border); border-radius:16px; padding:22px; margin-bottom:16px; }}
    .btn {{ appearance:none; border:1px solid rgba(167,139,250,.4); background:linear-gradient(135deg,#7c3aed,#6d28d9); color:#fff; padding:11px 18px; border-radius:10px; font-weight:700; cursor:pointer; font-size:.9rem; }}
    .alt-btn {{ width:100%; text-align:left; padding:12px 14px; border-radius:11px; border:1px solid var(--border); background:var(--surface); color:var(--text); margin-top:8px; cursor:pointer; font-size:.92rem; line-height:1.45; }}
    .alt-btn:hover {{ border-color:var(--purple-l); }}
    .alt-btn.ok {{ border-color:var(--ok); background:rgba(16,185,129,.16); }}
    .alt-btn.err {{ border-color:var(--err); background:rgba(239,68,68,.16); }}
    .empty {{ text-align:center; padding:38px 18px; border:1px dashed var(--border); border-radius:16px; color:var(--muted); }}
    footer {{ text-align:center; font-size:.8rem; color:var(--muted); padding:18px; border-top:1px solid var(--border); }}
  </style>
</head>
<body>
  <div class="container">
    <h1>Quiz de <span>Biologia</span></h1>
    <p class="sub">Pratique questões comentadas por disciplina.</p>
    <div id="quizRoot"></div>
  </div>
  <footer>📅 Última atualização: <strong>{hoje}</strong></footer>
  <script>
    const QUESTOES = {payload};
    let idx = 0, score = 0, answered = false;
    function esc(s) {{ return String(s).replace(/[&<>"']/g, m => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[m])); }}
    function render() {{
      const root = document.getElementById('quizRoot');
      if (!QUESTOES.length) {{
        root.innerHTML = '<div class="empty">Nenhuma questão cadastrada ainda. Adicione questões em <code>materias/docs/Questões/Banco_de_Questões.md</code> e rode <code>python3 scripts/publicar.py</code>.</div>';
        return;
      }}
      if (idx >= QUESTOES.length) {{
        root.innerHTML = `<div class="card"><h2>🎉 Fim da rodada!</h2><p style="margin:12px 0;color:var(--muted);">Acertos: <strong>${{score}} / ${{QUESTOES.length}}</strong></p><button class="btn" onclick="idx=0;score=0;render();">Jogar Novamente</button></div>`;
        return;
      }}
      answered = false;
      const q = QUESTOES[idx];
      const altsHtml = Object.entries(q.alternativas).map(([k, v]) =>
        `<button class="alt-btn" id="alt-${{k}}" onclick="pick('${{k}}')"><strong>${{k}})</strong> ${{esc(v)}}</button>`
      ).join('');
      root.innerHTML = `
        <div class="card">
          <div style="font-size:.78rem;color:var(--purple-l);font-weight:700;margin-bottom:8px;">${{esc(q.disciplina)}} · ${{esc(q.assunto)}} (${{idx+1}}/${{QUESTOES.length}})</div>
          <p style="font-size:1rem;line-height:1.55;margin-bottom:14px;">${{esc(q.enunciado)}}</p>
          <div>${{altsHtml}}</div>
          <div id="fbBox" style="display:none;margin-top:14px;padding:12px;border-radius:10px;background:rgba(14,20,36,.9);border:1px solid var(--border);font-size:.88rem;line-height:1.5;"></div>
          <button class="btn" id="nextBtn" style="display:none;margin-top:14px;" onclick="idx++;render();">Próxima →</button>
        </div>`;
    }}
    function pick(k) {{
      if (answered) return;
      answered = true;
      const q = QUESTOES[idx];
      if (k === q.gabarito) score++;
      document.getElementById('alt-' + q.gabarito)?.classList.add('ok');
      if (k !== q.gabarito) document.getElementById('alt-' + k)?.classList.add('err');
      const fb = document.getElementById('fbBox');
      fb.style.display = 'block';
      fb.innerHTML = `<strong>${{k === q.gabarito ? '✅ Acertou!' : '❌ Gabarito: ' + q.gabarito}}</strong><br><div style="margin-top:6px;color:var(--muted);">${{esc(q.explicacao || '')}}</div>`;
      document.getElementById('nextBtn').style.display = 'inline-block';
    }}
    render();
  </script>
</body>
</html>"""
    OUT_QUIZ_PORTAL.write_text(html, encoding="utf-8")
    OUT_QUIZ_DOCS.write_text(html, encoding="utf-8")
    print(f"[OK] Quiz gerado ({len(questoes)} questões) -> {OUT_QUIZ_DOCS}")


if __name__ == "__main__":
    build()
