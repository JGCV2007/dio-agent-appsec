# Matriz qualitativa de risco

Esta matriz ajuda a priorizar achados de segurança. É uma estimativa de triagem, não uma métrica universal nem substituto de análise contextual.

## Escalas

### Probabilidade (P)

| Nota | Critério orientativo |
|---:|---|
| 1 — Rara | Exige condições muito improváveis e controles fortes dificultam o cenário |
| 2 — Improvável | Possível, mas requer pré-condições pouco comuns |
| 3 — Possível | Há caminho plausível, com algumas barreiras ou dependências |
| 4 — Provável | Caminho direto, condições comuns e controles limitados |
| 5 — Quase certa | Exposição ampla, exploração simples e poucas barreiras efetivas |

### Impacto (I)

| Nota | Critério orientativo |
|---:|---|
| 1 — Insignificante | Efeito localizado, sem dado sensível ou interrupção relevante |
| 2 — Baixo | Impacto limitado e facilmente reversível |
| 3 — Moderado | Afeta parte dos dados, usuários ou operação |
| 4 — Alto | Pode comprometer dados importantes, privilégios ou serviço crítico |
| 5 — Severo | Potencial de impacto amplo em confidencialidade, integridade ou disponibilidade |

## Cálculo e faixas

**Pontuação = P × I**, de 1 a 25.

| Pontuação | Nível | Prioridade indicativa |
|---:|---|---|
| 20–25 | Crítico | Tratar imediatamente; avaliar contenção |
| 12–19 | Alto | Corrigir com prioridade |
| 6–11 | Médio | Planejar correção e monitorar |
| 1–5 | Baixo | Corrigir conforme ciclo normal |

## Exemplo didático

Uma consulta SQL vulnerável em uma rota de autenticação de uma aplicação de laboratório:

- Probabilidade: 4 (entrada controlada pelo usuário chega diretamente à consulta).
- Impacto: 4 (pode comprometer o controle de acesso e expor dados conforme permissões do banco).
- Pontuação: 16 — **Alto**.

O exemplo não é uma avaliação de um sistema real. A pontuação deve mudar conforme exposição, privilégios, dados, controles compensatórios e alcance real.

## Como evitar falsa precisão

- Explique por que escolheu P e I.
- Separe impacto potencial de impacto demonstrado.
- Considere exposição, autenticação, privilégios, segmentação e detecção.
- Registre incertezas e evidências ausentes.
- Reavalie depois da correção e após mudanças de contexto.
