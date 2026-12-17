# Setup do GitHub

## 1. Proteção da `main` (ruleset)
Faça **depois** do primeiro PR, para o check `quality` já existir.

> No plano GitHub Free, rulesets só valem em repositório **público**. Privado exige GitHub Pro.

*Ruleset* é um conjunto de regras aplicado a um branch.

1. Settings → Rules → Rulesets → New branch ruleset.
2. Nome `protege-main`, Enforcement status: **Active**.
3. Target branches: Include default branch.
4. Marque: Restrict deletions, Block force pushes.
5. Marque: Require a pull request before merging, com **0 aprovações** (você não aprova o próprio PR).
6. Marque: Require status checks to pass, e adicione `quality`.
7. Save.

Em Settings → General → Pull Requests: deixe só **Squash merging** (um commit por PR) e ative **Automatically delete head branches**.

Em Settings → Advanced Security: ative Dependabot alerts e Secret scanning / Push protection, se disponíveis.

## 2. Labels
*Label* é uma etiqueta para classificar Issues. Com o GitHub CLI (`gh`):

```powershell
gh label create feat --color 1D76DB --description "Funcionalidade" --force
gh label create fix --color D73A4A --description "Correção" --force
gh label create docs --color 0075CA --description "Documentação" --force
gh label create seo --color 0E8A16 --description "Busca orgânica" --force
gh label create security --color B60205 --description "Segurança e LGPD" --force
gh label create chore --color C5DEF5 --description "Infra e manutenção" --force
```

## 3. GitHub Projects (quadro Kanban)
1. Seu perfil → Projects → New project → Board. Nome: `Site Trader`.
2. Colunas: `Backlog`, `A fazer`, `Em andamento`, `Em revisão`, `Feito`.
3. No repositório: aba Projects → Link a project.
4. No projeto: Workflows → ative *Item added to project* (Backlog), *Item closed* e *Pull request merged* (Feito); e *Auto-add to project* para o repositório.
5. Limite pessoal: no máximo 1 ou 2 itens em andamento.

Em cada PR, escreva `Closes #N` para fechar a Issue no merge.

## 4. Issues da Fase 1
Crie nesta ordem. Sugestão: milestone `Fase 1`.

---

### Issue 1
**Título:** Setup do projeto, esqueleto FastAPI e primeiro deploy no Render
**Labels:** chore, security

**Objetivo:** ter a aplicação mínima no ar, com deploy contínuo.

**Tarefas**
- [ ] App FastAPI com `GET /health`
- [ ] Configuração por variáveis de ambiente (pydantic-settings)
- [ ] Headers: nosniff, X-Frame-Options, Referrer-Policy, CSP
- [ ] CORS restrito a `ALLOWED_ORIGINS`
- [ ] Erros sem stack trace em produção
- [ ] Web service no Render (branch `main`)

**Pronto quando:** `/health` responde 200 na URL pública, com os headers, e o CI está verde.

---

### Issue 2
**Título:** Motor matemático de Monte Carlo (domínio puro)
**Labels:** feat

**Objetivo:** calcular as simulações sem depender de web ou banco.

**Tarefas**
- [ ] Entradas tipadas e validadas
- [ ] Simulação vetorizada com NumPy e semente (seed) opcional
- [ ] Curvas P10, P50 e P90
- [ ] Drawdown máximo médio e extremo (definir o percentil)
- [ ] Probabilidade de ruína / drawdown limite
- [ ] Expectativa matemática
- [ ] Definir risco por trade: valor fixo ou % do capital

**Pronto quando:** testes cobrem casos conhecidos (win rate 0% e 100%, seed reproduzível) e a cobertura de `domain` é de pelo menos 90%.

---

### Issue 3
**Título:** API de simulação com validação e rate limit
**Labels:** feat, security

**Tarefas**
- [ ] `POST /api/simulacoes`
- [ ] Limites de simulações, trades e do produto entre eles
- [ ] Rate limit por IP, considerando o proxy do Render
- [ ] Limite de tamanho do corpo da requisição
- [ ] Medir tempo e memória no Render Free e ajustar os limites

**Pronto quando:** entrada inválida retorna 422, excesso retorna 429 e há testes para ambos.

---

### Issue 4
**Título:** Banco PostgreSQL (Neon e Docker) para salvar cenários
**Labels:** feat, security

**Tarefas**
- [ ] `docker-compose.yml` com PostgreSQL
- [ ] Migração `001` com a tabela de cenários e resultados (resumo em JSONB)
- [ ] UUID público; coluna de dono anulável para a Fase 2
- [ ] Repositório com psycopg e queries parametrizadas
- [ ] Prazo de retenção e rotina de limpeza
- [ ] PostgreSQL no CI para testes de integração

**Pronto quando:** salvar e consultar funciona local e no Neon, e não existe SQL montado por concatenação.

---

### Issue 5
**Título:** Frontend do simulador com SEO técnico
**Labels:** feat, seo

**Tarefas**
- [ ] HTML semântico com um único `<h1>`
- [ ] Formulário acessível e gráfico em SVG ou Canvas
- [ ] CSS modular e JS com `type="module"`, sem `innerHTML` com dados
- [ ] `title`, description, canonical e JSON-LD (`WebApplication`)
- [ ] `robots.txt` e `sitemap.xml`
- [ ] Texto explicativo sobre Monte Carlo, drawdown e expectativa

**Pronto quando:** Lighthouse mobile atinge pelo menos 90 em Performance, SEO e Acessibilidade.

---

### Issue 6
**Título:** Política de Privacidade, Termos de Uso e LGPD
**Labels:** docs, security

**Tarefas**
- [ ] `/politica-de-privacidade` e `/termos-de-uso`, com links no rodapé
- [ ] Informar Render, Neon, transferência internacional, logs com IP e retenção
- [ ] Canal de contato do titular
- [ ] Aviso: ferramenta educativa, não é recomendação de investimento
- [ ] Sem cookies não essenciais (se entrar analytics, rever o aviso)

**Pronto quando:** as páginas estão publicadas e refletem o que o sistema realmente faz.

## Conteúdo futuro (SEO)
| URL | Busca alvo |
|---|---|
| `/` | simulador de monte carlo para day trade e swing trade |
| `/drawdown-maximo` | o que é e como calcular drawdown máximo |
| `/expectativa-matematica` | expectativa matemática no trading |
| `/risco-de-ruina` | risco de ruína no trade |
| `/diario-de-trades` | diário de trades (Fase 2) |
