# Isolamento entre clientes: a função que ninguém vê e todo mundo cobra

Produto multi-cliente não quebra no recurso bonito. Quebra quando o cliente A enxerga dado do cliente B — nem que seja por um segundo, nem que seja "só um nome". Isolamento é requisito de nascimento, não remendo de depois.

## Como tratamos na CodeCrew

1. **Identidade em toda requisição**: cada chamada carrega o tenant do dono da chave/sessão; rota sem tenant identificado não responde dado de ninguém.
2. **Chave por cliente, revogável**: o agente do cliente usa a chave dele, com escopo e auditoria. Revogar uma chave não derruba os outros.
3. **Teste de vazamento como teste de regressão**: tentar ler, listar e alterar recurso de outro tenant faz parte da suíte — se um dia passar, o build reprova.
4. **Status verdadeiro**: painel mostra conectado só quando a conexão real confirma. Status otimista é mentira com interface bonita.
5. **Erro assume na hora**: quando algo vaza ou falha, o relatório diz o que aconteceu, a causa e a correção. Esconder erro de isolamento destrói mais que o erro.

É assim nos produtos do ecossistema — MindCreator, Consulta CNPJ IA, SAP CodeCrew e OniJus: https://codecrew.com.br

— Fernando Olm de Lima, fundador da CodeCrew
