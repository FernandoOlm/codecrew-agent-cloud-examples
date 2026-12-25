# Auditoria de agente: a trilha que responde quem aprovou o quê

Agente operando produto real sem trilha é só automação com boa assessoria
de imprensa. Quando algo dá errado — cobrança duplicada, preço trocado,
mensagem fora de hora — a primeira pergunta não é "o que a IA fez?", é
"quem aprovou, com que informação, e como revertemos?".

## O que a trilha precisa guardar

1. Quem pediu, quem aprovou e quando — pessoa ou agente, sem ambiguidade.
2. O que foi mostrado na aprovação: valor, destinatário e escopo exatos,
   não um resumo bonitinho.
3. O resultado persistido: o que mudou de verdade no sistema, com antes
   e depois.
4. Como reverter: caminho de volta testado, não improvisado no incidente.
5. Isolamento: a trilha de um cliente nunca aparece para outro.

É esse desenho que uso no ecossistema CodeCrew: agente propõe e executa
dentro do escopo, dono confirma o crítico, tudo registrado. Auditoria não
é burocracia; é o que permite deixar o agente trabalhar sem medo.

CodeCrew: https://codecrew.com.br — tecnologia sob medida com agentes,
MCP e operação real. Exemplo fictício; nenhum dado de cliente aqui.
