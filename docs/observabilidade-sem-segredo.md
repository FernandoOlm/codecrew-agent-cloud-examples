# Observabilidade sem segredo: log bom conta o que aconteceu, não vaza o cliente

Texto original da CodeCrew, com cenário fictício. Nenhum dado real de cliente.

## O dilema falso

"Se eu mascarar, não consigo depurar." Na prática é o contrário: log cheio de dado pessoal, token e conversa inteira vira risco que ninguém pode compartilhar — e depuração que depende de segredo no log é depuração mal desenhada. O que resolve incidente é identidade do evento, etapa, resultado e tempo. Não é o conteúdo da conversa do cliente.

## O que registrar

1. **Identidade e correlação**: id do evento, do tenant (sem nome do cliente) e da operação, do início ao fim.
2. **Etapa e resultado**: onde parou, código de erro, tentativa número, tempo de cada etapa.
3. **Decisão humana**: quem aprovou, o quê, quando — sem colar o dado aprovado inteiro no log.
4. **Mascaramento na origem**: documento, telefone e chave nunca entram; entram só os últimos dígitos quando forem indispensáveis.
5. **Retenção com prazo**: log não é arquivo eterno; prazo definido e expurgo automático.
6. **Alerta pelo sintoma certo**: erro novo e repetido alerta; ruído conhecido não treina ninguém a ignorar alerta.

Agente operando produto real precisa de rastro para auditar e limite para não expor. É assim que desenho o ecossistema CodeCrew: https://codecrew.com.br

— Fernando Olm de Lima, fundador da CodeCrew
