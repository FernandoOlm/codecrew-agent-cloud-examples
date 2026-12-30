# Revisão de diff de agente: pequeno, explicado, reversível

Texto original da CodeCrew. Sem dado de cliente.

## Por que importa

Agente de IA produz código rápido; o risco não é a velocidade, é o diff que ninguém leu. Mudança grande sem explicação vira caixa-preta: funciona hoje, ninguém sabe desfazer amanhã.

## Regras que uso no ecossistema CodeCrew

1. **Diff pequeno por entrega**: uma mudança, um motivo. Misturou assuntos, separa.
2. **Explicação junto**: o que muda, por que muda e o que NÃO muda — comportamento preservado também se declara.
3. **Teste antes do "pronto"**: unitário da peça e caminho completo do usuário, com evidência, não adjetivo.
4. **Reversível**: backup ou rollback nomeado antes de publicar; produção quebrada não recebe correção empilhada sem aviso.
5. **Vizinho conferido**: páginas e serviços vizinhos validados depois da publicação, não só o alvo da mudança.
6. **Humano decide o crítico**: preço, dado de cliente, gasto e publicação sensível passam por aprovação expressa.

Agente bom não é o que escreve mais código. É o que deixa rastro que outro humano consegue auditar.

Ecossistema CodeCrew: https://codecrew.com.br

— Fernando Olm de Lima, fundador da CodeCrew
