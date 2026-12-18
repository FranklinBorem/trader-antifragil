# Contexto atual — Trader Antifragil

Documento mestre do estado do projeto. Atualizar em todo PR que mudar estado ou decisão.

Última atualização: 17/12/2026

## Produto
- **Fase 1 (atual):** simulador de Monte Carlo para traders.
- **Fase 2 (futura):** diário de trades que alimenta o simulador.

## Estado
- Fundação no GitHub e Issues criadas.
- Setup (Issue "Setup do projeto"): app FastAPI com `/health`, configuração por ambiente,
  headers de segurança, CORS restrito e erro 500 genérico, com testes.
- - Deploy no Render: https://trader-antifragil.onrender.com (`/health` validado em 18/12/2026).

## Stack proposta
| Camada | Escolha |
|---|---|
| Linguagem | Python 3.12 |
| API e páginas | FastAPI + Uvicorn + Jinja2 |
| Cálculo | NumPy |
| Banco | PostgreSQL (Neon; Docker local), psycopg 3 com SQL parametrizado |
| Migrações | arquivos `.sql` numerados em `migrations/` |
| Frontend | HTML, CSS e JavaScript sem framework e sem etapa de build |
| Qualidade | pytest, ruff, pip-audit, GitHub Actions |
| Hospedagem | Render (web service) |

## Arquitetura
`web` chama `domain` e `persistence`. `domain` não importa nenhum dos dois.

## Decisões
- Sem `APP_ENV`, a aplicação assume produção; `/docs` só em desenvolvimento.
- Um único serviço no Render entrega páginas e API (mesma origem).
- HTML renderizado no servidor, para indexação.
- Sem ORM na Fase 1.
- Sem login e sem dados de identificação na Fase 1.
- Cenários salvos usam UUID aleatório como identificador público.
- App e banco na mesma região (leste dos EUA).

## Restrições conhecidas
- Render Free: 512 MB de RAM, 0,1 CPU, hiberna após 15 min sem tráfego (cerca de 1 min para voltar).
- Neon Free: 1 GB e 100 CU-hora por projeto ao mês.
- Limites de simulação em `.env.example` são iniciais: medir no Render.

## Pendências
- Domínio próprio.
- Visibilidade do repositório (público ou privado).
- Estratégia contra a hibernação antes de investir em SEO.
- Texto jurídico de Privacidade e Termos (revisar antes de publicar).

## Próximo passo
1. Ativar a proteção da `main` (ruleset) exigindo o check `quality`.
2. Issue "Motor matemático de Monte Carlo": definir antes se o risco por trade é valor fixo ou % do capital.
