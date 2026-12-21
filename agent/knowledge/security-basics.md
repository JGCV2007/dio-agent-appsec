# Fundamentos de segurança de aplicações

## Conceitos essenciais

- **Ativo:** dado, serviço, sistema ou recurso que precisa ser protegido.
- **Ameaça:** circunstância ou agente capaz de causar dano a um ativo.
- **Vulnerabilidade:** fraqueza em código, configuração, processo ou arquitetura que pode ser explorada.
- **Exploração:** uso de uma vulnerabilidade em condições específicas.
- **Risco:** combinação contextual da probabilidade de um evento e da magnitude de seu impacto.
- **Controle:** medida preventiva, detectiva ou corretiva que reduz probabilidade ou impacto.

Uma vulnerabilidade não significa automaticamente que houve comprometimento. A exposição, os privilégios, os controles e o contexto influenciam o risco.

## Tríade CIA

| Pilar | Significado | Exemplo |
|---|---|---|
| Confidencialidade | A informação só é acessada por quem tem autorização | Impedir leitura de dados de outros usuários |
| Integridade | A informação não é alterada indevidamente | Validar autorização antes de atualizar registros |
| Disponibilidade | Sistemas e dados permanecem acessíveis quando necessários | Evitar que uma entrada cause indisponibilidade |

Uma falha pode afetar mais de um pilar. Descreva o impacto observado em vez de presumir todos.

## Boas práticas

1. Validar entradas conforme o contexto, sem confiar no cliente.
2. Usar APIs seguras e consultas parametrizadas para acesso a banco.
3. Aplicar autenticação e autorização no servidor, com menor privilégio.
4. Armazenar senhas com algoritmos próprios para hashing de senha e parâmetros atuais.
5. Proteger segredos fora do código e do controle de versão.
6. Atualizar dependências e remover componentes sem suporte.
7. Tratar erros sem revelar consultas, tokens, caminhos internos ou dados sensíveis.
8. Registrar eventos de segurança sem gravar senhas ou segredos.
9. Criar testes automatizados para regressões.
10. Revisar configurações de produção e limitar exposição de serviços.

## SQL Injection

SQL Injection ocorre quando dados controlados por um usuário são incorporados à estrutura de uma consulta SQL, permitindo que a entrada altere a intenção da instrução. A causa clássica é construir SQL por concatenação ou interpolação.

**Prevenção primária:** consultas parametrizadas (prepared statements), nas quais o código SQL e os valores são enviados separadamente ao driver. Escapar caracteres manualmente não substitui parametrização.

Referências:
- OWASP Top 10 A03:2021 Injection: https://owasp.org/Top10/A03_2021-Injection/
- OWASP SQL Injection Prevention: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- CWE-89: https://cwe.mitre.org/data/definitions/89.html

## Mapeamento MITRE ATT&CK

MITRE ATT&CK T1190 (Exploit Public-Facing Application) descreve exploração de uma aplicação exposta. Pode ser um mapeamento contextual quando uma SQL Injection é explorada por meio de uma aplicação pública, mas não é uma etiqueta universal para toda ocorrência de SQL Injection. Use CWE-89 para classificar a fraqueza e ATT&CK para descrever comportamento adversário quando o contexto justificar.

Referência: https://attack.mitre.org/techniques/T1190/

## Análise responsável

- Confirme propriedade/autorização e escopo antes de testar.
- Prefira análise estática e testes locais com dados sintéticos.
- Registre versão, ambiente, evidência, impacto e limitações.
- Não confunda ausência de achados com prova de ausência de vulnerabilidades.
