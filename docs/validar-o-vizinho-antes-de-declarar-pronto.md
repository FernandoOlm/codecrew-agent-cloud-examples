# Publicou um site, quebrou o vizinho: validar o conjunto

Servidor compartilhado tem um vício: a mudança é local, o estrago é
coletivo. Declarar pronto olhando só a página alterada é como conferir
um cômodo e ignorar o resto da casa.

## Validação que enxerga o conjunto

1. Liste tudo que mora na mesma máquina antes de publicar.
2. Depois: cada site vizinho respondendo, com assets carregando de
   verdade — não só o HTML.
3. Fluxos críticos de cada produto tocados de leve: login, página
   pública, API que o cliente usa.
4. Logs sem erro novo e nenhum dado existente apagado no caminho.
5. Relatório com evidência por item: status, tamanho, o que ficou
   pendente. Adjetivo não é prova.

É assim que opero o ecossistema CodeCrew, com agentes e confirmação
humana: https://codecrew.com.br
