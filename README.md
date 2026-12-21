# DIO Agent — AppSec Edition

> Uma evolução educacional do DIO Agent com foco em Application Security (AppSec), análise segura de código e aprendizagem prática em laboratórios próprios.

## Por que esta especialização?

A segurança de aplicações precisa fazer parte do ciclo de desenvolvimento, não ser tratada apenas depois de um incidente. Esta edição amplia o papel de mentor do DIO Agent para ensinar fundamentos de AppSec, reconhecer falhas comuns, explicar impacto e orientar correções verificáveis.

O projeto foi especializado para:
- identificar padrões inseguros em código fornecido pelo estudante;
- explicar vulnerabilidades com contexto, impacto e referências;
- priorizar achados com uma matriz qualitativa de probabilidade × impacto;
- propor correções seguras e validar novamente;
- exigir contexto e autorização antes de orientar atividades em servidores ou ambientes;
- manter os exercícios restritos a código local e laboratórios próprios/autorizados.

## O que mudou

| Arquivo | Alteração |
|---|---|
| `AGENTS.md` | Persona operacional e registro da nova skill AppSec; regras de escopo, autorização e validação |
| `agent/persona.md` | Especialização do mentor em AppSec, mantendo didática e foco educacional |
| `agent/knowledge/security-basics.md` | Conceitos de vulnerabilidade, ameaça, risco, CIA, priorização e referências |
| `skills/vulnerability-analysis/SKILL.md` | Processo reproduzível de análise, correção e revarredura |
| `lab/sql-injection/app.py` | Exemplo didático de autenticação vulnerável e versão parametrizada |
| `lab/sql-injection/test_app.py` | Testes automatizados para demonstrar a falha e validar a correção |
| `docs/risk-matrix.md` | Critérios de probabilidade, impacto e classificação |
| `evidence/README.md` | Como reproduzir e registrar evidências reais, sem prints inventados |

## Comece em 3 passos

### 1. Clone e entre no projeto

```bash
git clone https://github.com/JGCV2007/dio-agent-appsec.git
cd dio-agent-appsec
```

### 2. Abra a pasta em um harness compatível

Abra a raiz do repositório no Claude Code, Codex, OpenCode, Google Antigravity ou Hermes. O harness deve carregar `AGENTS.md`. Não é necessário instalar dependências externas para o laboratório SQL Injection: ele usa apenas a biblioteca padrão do Python 3.

### 3. Experimente

Peça ao agente: “Analise o laboratório em `lab/sql-injection/app.py`, explique a vulnerabilidade, valide os testes e proponha a correção”.

## Laboratório: SQL Injection

O laboratório usa um banco SQLite temporário em memória e dados fictícios. A primeira função concatena a entrada diretamente no SQL; a segunda usa parâmetros vinculados.

```bash
python -m unittest discover -s lab/sql-injection -v
python lab/sql-injection/app.py
```

O teste demonstra que uma entrada manipulada consegue contornar a verificação na função vulnerável, enquanto a versão parametrizada a trata como dado literal. Não há rede, serviço externo, credenciais reais ou alvo de terceiros.

**Correção central:** usar consultas parametrizadas, nunca concatenar dados não confiáveis na instrução SQL. Em aplicações reais, complemente isso com privilégios mínimos no banco, tratamento seguro de erros e testes.

## Matriz de risco

A skill estima probabilidade e impacto em escala de 1 a 5. O produto orienta a prioridade (Crítico, Alto, Médio ou Baixo), mas não substitui análise contextual. Veja [docs/risk-matrix.md](docs/risk-matrix.md).

## Segurança e limites

- Analise somente código que você possui ou tem autorização explícita para avaliar.
- Execute testes em ambiente local, isolado e com dados fictícios.
- Antes de sugerir comandos para servidores, o agente deve esclarecer propriedade/autorização, objetivo, escopo, ambiente, exposição e impacto operacional.
- Não execute exploração contra sistemas públicos ou de terceiros.
- Não exponha segredos, tokens, dados pessoais ou credenciais em evidências.
- A classificação de risco é uma estimativa explicável, não uma garantia de segurança.

## Evidências

Não incluí capturas de tela fictícias. A pasta [evidence/](evidence/README.md) descreve como gerar evidências reproduzíveis: saída dos testes, comparação entre consultas e registro da conversa no harness. Adicione prints reais depois de executar o agente no seu próprio ambiente.

## Referências

- [OWASP Top 10 — A03:2021 Injection](https://owasp.org/Top10/A03_2021-Injection/)
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [CWE-89 — Improper Neutralization of Special Elements used in an SQL Command](https://cwe.mitre.org/data/definitions/89.html)
- [MITRE ATT&CK T1190 — Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) (mapeamento contextual: não é uma classificação automática de toda SQL Injection)

## Estrutura

```text
dio-agent-appsec/
├── AGENTS.md
├── README.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       └── security-basics.md
├── docs/
│   └── risk-matrix.md
├── evidence/
│   └── README.md
├── lab/
│   └── sql-injection/
│       ├── app.py
│       └── test_app.py
└── skills/
    └── vulnerability-analysis/
        └── SKILL.md
```

## Créditos e escopo

Este repositório é uma adaptação educacional independente baseada na estrutura pública do [DIO Agent original](https://github.com/digitalinnovationone/dio-agent). Não é um repositório oficial da DIO. A especialização AppSec foi acrescentada para fins de estudo e demonstração.
