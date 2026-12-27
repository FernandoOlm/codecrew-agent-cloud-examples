# Bastidor: deploy com checklist, não com torcida

Produto no ar não perdoa pressa. O ritual que uso no ecossistema
CodeCrew é chato de propósito: entender a máquina antes, backup datado,
publicar só o artefato pronto, validar site e assets, e voltar atrás
se qualquer conferência falhar.

## O checklist que evita a tela branca

1. Estado antes: processos, portas, o que está de pé e o que não pode
   cair junto.
2. Backup datado do que será substituído, dados e configuração
   preservados integralmente.
3. Permissões conferidas logo após publicar — HTML 200 com bundle
   inacessível é página quebrada, não deploy feito.
4. Validação externa: páginas afetadas e vizinhas, JS/CSS com tamanho
   real, fluxo alterado funcionando de verdade.
5. Falhou? Rollback pelo backup, produção restaurada, e só então o
   relatório — parcial é parcial, pronto só com prova.

CodeCrew: https://codecrew.com.br — ecossistema de produtos operados
com agentes, confirmação humana e auditoria. Exemplo de processo;
nenhum cliente real aqui.
