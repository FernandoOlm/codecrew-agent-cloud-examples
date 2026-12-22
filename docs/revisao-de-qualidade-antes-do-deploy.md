# Revisão de qualidade antes do deploy: o que um agente precisa provar

Peça isolada verde não é produto. Antes de qualquer publicação, o agente que construiu precisa provar o caminho completo do usuário real — não só o teste unitário da parte que ele mexeu. Este é o checklist que aplico no ecossistema CodeCrew.

## Antes de dizer "pronto"

- [ ] **Caminho completo provado:** do primeiro clique/mensagem até o resultado final persistido, com dados e formatos reais de uso.
- [ ] **Menu e navegação:** página nova nasce no menu; página interna mantém o menu superior. Função enterrada é função que não existe.
- [ ] **Mobile conferido:** leitura, toque e quebra de layout no aparelho, não só no desktop.
- [ ] **Isolamento:** um cliente/tenant nunca vê dado, sessão ou bot de outro. Status exibido reflete a conexão real, nunca "conectado" decorativo.
- [ ] **Confirmação humana no crítico:** cobrança, envio e alteração destrutiva pedem confirmação do dono, com prévia do que vai sair.
- [ ] **Auditoria:** quem fez, o quê, quando — inclusive quando quem fez foi o agente do próprio cliente via ferramentas oficiais MCP.
- [ ] **Rollback pronto:** backup datado do que será substituído e caminho de volta testado antes, não inventado durante o incidente.
- [ ] **Validação externa:** site e arquivos que ele referencia respondendo de verdade. Página inicial abrindo não prova que o resto carregou.

## A divisão de teste

Teste unitário, integração e prova do caminho real são de quem constrói. O teste do dono é qualidade e aceite no aparelho real — nunca depuração de caminho não provado. Se algo só pode ser provado no aparelho dele, isso é dito exatamente assim, junto do que já foi provado.

É assim que produtos como MindCreator, Consulta CNPJ IA, SAP CodeCrew e OniJus evoluem sem virar gambiarra: agente opera, humano aprova o crítico, evidência fecha a conversa.

https://codecrew.com.br

— Fernando Olm de Lima, fundador da CodeCrew
