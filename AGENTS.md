# Diretrizes do Workspace — Centro de Estudos Sosô (Área Biológica)

Este workspace concentra os materiais de estudo, banco de questões, cadernos de erros, fichas de revisão e o portal estático (HTML + PWA) do **Centro de Estudos Sosô — Área Biológica**, publicado no GitHub Pages em `https://migadealuguelrj.github.io/centroestudos/` a partir da pasta `docs/`.

---

## 1. Estrutura Canônica do Projeto

- **Matérias de Estudo (`materias/<Disciplina>/`):**
  - Ex.: `materias/Biologia_Celular/` (e futuras disciplinas como `Genetica/`, `Ecologia/`, `Fisiologia/`, `Bioquimica/`, `Microbiologia/`, `Botanica/`, `Zoologia/`, `Evolucao/`, etc.).
  - `Anotações Soltas.md` — **Buffer temporário (descartável):** deve ser totalmente limpo após o processamento.
  - `Caderno de Erros.md` — **Cumulativo e permanente (NUNCA descartar):** registra erros cometidos em questões com data, pegadinha, alternativa marcada vs. gabarito e lição aprendida.
  - Notas didáticas definitivas: `<Disciplina>_T<topico>_<Assunto>.md` (ex.: `Biologia_Celular_T01_Membrana_Plasmatica.md`).

- **Ecossistema de Apoio (`materias/docs/`):**
  - `materias/docs/dicas/<Disciplina>_DICAS.md` — Material bruto literal das dicas e frases de memorização agrupadas por `## <Assunto>` (**NUNCA descartar**).
  - `materias/docs/Questões/Banco_de_Questões.md` — Banco único consolidado, separado por seções `## <Disciplina>` (ex.: `## Biologia Celular`).

- **Portal e Build (`portal/`, `scripts/`, `docs/`):**
  - `portal/` — Templates e assets fonte (`portal_template.html`, `manifest.webmanifest`, `sw.js`, `icons/`).
  - `scripts/gerar_fichas.py` — Compila `portal/fichas.html` e `docs/fichas.html` a partir de `materias/docs/dicas/*_DICAS.md`.
  - `scripts/gerar_quiz.py` — Compila `portal/quiz.html`, `docs/quiz.html` e `data/banco_questoes.json` a partir de `materias/docs/Questões/Banco_de_Questões.md`.
  - `scripts/publicar.py` — Orquestra a geração completa (`gerar_fichas.py` + `gerar_quiz.py`), injeta a navegação entre abas e publica os arquivos finais em `docs/`.
  - `docs/` — **Saída compilada para o GitHub Pages** (`index.html`, `quiz.html`, `fichas.html`, `data/banco_questoes.json`, `manifest.webmanifest`, `sw.js`, `icons/`, `.nojekyll`). **Não editar `docs/` manualmente** — sempre regerar via `python3 scripts/publicar.py`.

> **Sem Anki:** Este projeto não utiliza Anki. Toda a retenção ativa é feita exclusivamente via Notas Didáticas, Caderno de Erros, Fichas de Revisão (`fichas.html`) e Quiz (`quiz.html`).

---

## 2. Tom de Escrita e Estrutura Didática (Material Teórico)

### Tom de Escrita
- Nunca usar tom frio ou enciclopédico de apostila.
- Usar tom de **conversa de café**, analogias do cotidiano (ex.: célula como fábrica/cidade, membrana plasmática como portaria seletiva), pequenas histórias e mnemônicos.
- Destacar **pegadinhas clássicas de banca/vestibular** quando relevante.
- Sempre conectar tópicos da Biologia entre si (ex.: Biologia Celular com Bioquímica, Genética com Evolução, Fisiologia com Ecologia).

### Estrutura Padrão dos 9 Passos
Ao elaborar ou ampliar material didático em `materias/<Disciplina>/<Disciplina>_T<topico>_<Assunto>.md`:
1. **Do que se trata?** — Conceito central em linguagem simples
2. **Por que cai em prova?** — Relevância e como costuma ser cobrado
3. **Como as partes se conectam?** — Relação com outros tópicos da Biologia
4. **Pegadinhas clássicas** — Distorções comuns de enunciado e vocabulário
5. **O que separa quem acerta de quem erra?** — Detalhe fino que decide a questão
6. **Onde eu erraria e por quê?** — Erro intuitivo e por que é tentador
7. **Como memorizar sem decorar?** — Mnemônico, analogia ou história
8. **O que revisar e quando?** — Pontos de alta incidência
9. **Lição para outras matérias** — Padrão que se repete em outros temas

### Callouts Obsidian-Compatíveis
Distribuir de 3 a 6 callouts por nota (1 a 2 logo no início, com linha em branco entre callouts):
- `> [!pegadinha]` — Armadilha clássica de prova
- `> [!alerta]` — Cuidado ou erro comum
- `> [!dica]` — Atalho ou dica prática
- `> [!resumo]` — Síntese do ponto
- `> [!memorizar]` — Mnemônico / frase para gravar
- `> [!conexao]` — Ponte com outra disciplina/tópico
- `> [!info]` — Informação adicional

### Higienização Editorial das Notas
- **Zero referências internas:** proibido usar wikilinks (`[[...]]`), embeds (`![[...]]`), nomes de arquivos internos (`Banco_de_Questões.md`, `Anotações Soltas.md`, `*_DICAS.md`) ou metalinguagem sobre o cofre ("nesta nota", "deste dump").
- **Apenas teoria nas notas `*_T*.md`:** questões com enunciado, alternativas e gabarito vivem exclusivamente no `Banco_de_Questões.md`.

---

## 3. Regra das Dicas (`materias/docs/dicas/<Disciplina>_DICAS.md`)

Blocos identificados por **Dica para questões semelhantes**, **Resumo da estratégia**, **Estratégia de prova** ou **Frase de memorização** são ouro bruto e **nunca podem ser perdidos** quando `Anotações Soltas.md` é limpo.

Ao processar questões, faça **duas entregas**:
1. **Na nota teórica (`*_T*.md`)** — vira `> [!dica]` (ou `> [!memorizar]` para *Frase de memorização*).
2. **Em `materias/docs/dicas/<Disciplina>_DICAS.md`** — entra agrupada sob `## <Assunto>`, no formato de lista (`- [Badge] texto`).

### Regras do arquivo de dicas
- **Local:** centralizado em `materias/docs/dicas/<Disciplina>_DICAS.md` (ex.: `Biologia_Celular_DICAS.md`).
- **Nunca limpar:** é material cumulativo, não buffer.
- **Sem Q-CODE:** o rastreio é pelo assunto, nunca pelo código da questão.
- **Deduplicar por assunto:** se o mesmo assunto receber novas dicas, acrescente abaixo da seção `## <Assunto>` existente.
- **Índice no topo:** manter `**Assuntos cobertos:** A · B · C` (separados por ` · ` — ponto médio).
- **Badges obrigatórios:** todo item `- ...` deve iniciar com uma tag entre colchetes, como `[Regra de Ouro]`, `[Atenção]`, `[Cuidado]`, `[Pegadinha]`, `[Macete]`, `[Mnemônico]`, `[Conceito Central]`, `[Diferenciação Crucial]`, ou **`[Frase de Memorização]`** (que o `gerar_fichas.py` destaca automaticamente com cor diferenciada).
- **Linguagem impessoal e técnica:** proibido manter resquícios de alternativas (`A [Certa]`, `[Errada]`) ou diálogos pessoais ("você marcou", "seu erro").

Formato canônico:
```markdown
# Dicas — <Disciplina>

> [!info] Material de Revisão
> Blocos de dicas práticas e frases de memorização agrupados por assunto.

**Assuntos cobertos:** Assunto A · Assunto B

## Assunto A
- [Regra de Ouro] Afirmação técnica clara e autossuficiente.
- [Frase de Memorização] "Frase curta de memorização."
```

---

## 4. Regra do Caderno de Erros (`materias/<Disciplina>/Caderno de Erros.md`)

Ao processar `Anotações Soltas.md`, inspecione se há marcação de erro cometido (`Incorreto.`, `Você errou`, `Sua resposta:`, `[ERRO]`, `Errei`, etc.).

- **Cumulativo e permanente:** NUNCA descartar o `Caderno de Erros.md`.
- **Sem Q-CODE:** códigos de questão ficam apenas no `Banco_de_Questões.md`.

Formato canônico de cada entrada:
```markdown
### [YYYY-MM-DD] <Assunto Canônico> — <Subassunto / Foco do Erro> (<Banca>)
- **Assunto:** <Assunto Canônico> → <Subassunto específico>
- **Enunciado:** ...
- **Alternativa Marcada (Incorreta):** X — ...
- **Gabarito Oficial (Correto):** Y — ...
- **Pegadinha / Onde escorreguei:** ...
- **Lição Prática:** ...
```

---

## 5. Banco de Questões (`materias/docs/Questões/Banco_de_Questões.md`)

### Formato Obrigatório (Compatível com `scripts/gerar_quiz.py`)
O parser `gerar_quiz.py` espera exatamente esta estrutura sob cada seção `## <Disciplina>`:

```markdown
#### Q1 — Tema curto do assunto

**Enunciado:** Texto completo da questão.

- **A)** Texto da alternativa A
- **B)** Texto da alternativa B
- **C)** Texto da alternativa C
- **D)** Texto da alternativa D
- **E)** Texto da alternativa E

**Gabarito Oficial:** C

**Comentário/Resolução:**
Explicação biológica/conceitual detalhada que fundamenta o gabarito.

- **A) [Incorreta]** ...
- **B) [Incorreta]** ...
- **C) [Correta]** ...
- **D) [Incorreta]** ...
- **E) [Incorreta]** ...

> [!pegadinha]
> Destaque da armadilha ou detalhe decisivo da questão.

---
```

### Regras do Banco
- **Q-CODE é do Banco, nunca do Material:** identificadores (`Q\d+`) vivem **apenas** no `Banco_de_Questões.md`. Nunca gravar Q-CODEs em notas `*_T*.md`, `*_DICAS.md` ou `Caderno de Erros.md`.
- **Unicidade:** antes de inserir, verificar se o código ou enunciado já existe no `Banco_de_Questões.md`. Se já existir, não duplicar (mas aproveitar dicas, pegadinhas e erros normalmente).
- **Resolução comentada profunda:** toda questão cadastrada deve ter fundamentação técnica clara, análise individual das alternativas (A a E) e pelo menos um callout (`> [!pegadinha]`, `> [!dica]`, `> [!memorizar]` ou `> [!alerta]`). Proibido salvar comentários rasos ou vazios.

---

## 6. Fluxo de Organização, Build e Publicação (GitHub Pages)

Ao solicitar **"organizar anotações"** ou **"processar anotações soltas de [Matéria]"**:
1. Ler `materias/<Disciplina>/Anotações Soltas.md`.
2. Extrair questões e verificar duplicidade em `materias/docs/Questões/Banco_de_Questões.md`.
3. Inserir questões novas no `Banco_de_Questões.md` no formato completo acima.
4. Registrar eventuais erros em `materias/<Disciplina>/Caderno de Erros.md`.
5. Extrair dicas literais e frases de memorização para `materias/docs/dicas/<Disciplina>_DICAS.md`.
6. Integrar teoria, tabelas, macetes e callouts nas notas `materias/<Disciplina>/*_T*.md` (criando ou atualizando).
7. Limpar todo o conteúdo de `materias/<Disciplina>/Anotações Soltas.md`.
8. Recompilar o site estático:
   ```bash
   python3 scripts/publicar.py
   ```
9. **Publicar no GitHub Pages (`migadealuguelrj/centroestudos`):**
   - Este repositório usa configuração **local** isolada em `.git/config` (`Soraya Pamplona <migadealuguelrj@gmail.com>` + chave `/home/ricknote/.ssh/id_ed25519_migadealuguelrj`).
   - **Nunca** alterar a configuração global do Git no sistema.
   - Fazer `git add .`, `git commit -m "..."` e `git push` para atualizar `https://migadealuguelrj.github.io/centroestudos/`.

### Relatório Final Obrigatório
Toda execução de organização de disciplina, atualização de questões ou fichas deve encerrar com um resumo objetivo contendo:
- **Questões:** quantas questões novas foram adicionadas ao `Banco_de_Questões.md` (e quantas repetidas foram ignoradas).
- **Caderno de Erros:** se houve registro de novos erros em `materias/<Disciplina>/Caderno de Erros.md`.
- **Dicas e Fichas:** assuntos atualizados em `materias/docs/dicas/<Disciplina>_DICAS.md` e recompilação de `docs/fichas.html`.
- **Notas Teóricas:** arquivos `*_T*.md` criados ou atualizados.
- **Portal & GitHub Pages:** confirmação de execução de `python3 scripts/publicar.py` e status do `git push` para `migadealuguelrj/centroestudos`.
