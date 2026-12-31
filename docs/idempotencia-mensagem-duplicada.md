# Mensagem duplicada não pode virar venda duplicada: idempotência em agentes

Nota original da CodeCrew, com cenário fictício. Nenhum dado real de cliente.

## O problema

Sistema que opera por WhatsApp e agentes recebe o mesmo evento mais de uma vez: retry de rede, reconexão, clique repetido, webhook reenviado. Sem trava, o duplicado vira pedido duplicado, cobrança duplicada e estoque baixado duas vezes.

## A defesa

1. **Identidade por evento:** cada mensagem/comando carrega um identificador único de origem.
2. **Processamento idempotente:** repetir a mesma operação produz o mesmo resultado, sem efeito colateral novo.
3. **Estado antes de efeito:** conferir o que já foi feito antes de cobrar, baixar estoque ou enviar de novo.
4. **Confirmação humana no crítico:** preço, gasto e publicação sensível passam por dono, mesmo com agente rápido.
5. **Auditoria:** quem aprovou, o que mudou e qual evento originou — rastro para desfazer sem adivinhar.

Velocidade sem idempotência é só um jeito mais rápido de errar duas vezes.

## Ecossistema

MindCreator, Consulta CNPJ IA, SAP CodeCrew e OniJus em https://codecrew.com.br

— Fernando Olm de Lima, fundador da CodeCrew
