# 🧬 Centro de Estudos Sosô — Área Biológica

Plataforma de estudos estática (HTML + PWA) com **Quiz** e **Fichas de Revisão**, pronta para hospedagem gratuita no **GitHub Pages** a partir da pasta `docs/`.

## 📁 Estrutura
- `materias/docs/dicas/<Materia>_DICAS.md` — Fichas e frases de memorização agrupadas por `## Assunto`.
- `materias/docs/Questões/Banco_de_Questões.md` — Questões de múltipla escolha agrupadas por `## <Matéria>`.
- `scripts/publicar.py` — Compila `index.html`, `quiz.html` e `fichas.html` dentro de `docs/`.

## 🚀 Como gerar o site localmente
```bash
python3 scripts/publicar.py
```

## 🌐 Como ligar no GitHub dela
1. Crie o repositório no GitHub dela (ex.: `https://github.com/<usuario>/<repo>.git`).
2. Rode dentro desta pasta:
   ```bash
   git remote add origin https://github.com/<usuario>/<repo>.git
   git add .
   git commit -m "chore: setup inicial Centro de Estudos Soso"
   git push -u origin main
   ```
3. No GitHub: **Settings → Pages → Source: Deploy from a branch → Branch `main` / `/docs` → Save**.
# centroestudos
