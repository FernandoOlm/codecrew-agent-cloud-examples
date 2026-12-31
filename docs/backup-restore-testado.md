# Backup que nunca foi restaurado é só uma esperança com hash

Nota original da CodeCrew, com cenário fictício. Nenhum dado real de cliente.

## O erro comum

Rotina de backup rodando todo dia, arquivo gerado, ninguém nunca tentou voltar. No dia do incidente descobre-se que faltava uma pasta, a chave estava no mesmo servidor, ou o formato não abre na versão atual.

## Checklist mínimo

1. **Backup datado e íntegro**, com verificação de hash registrada.
2. **Cópia fora da máquina de origem** — backup no mesmo disco não sobrevive ao disco.
3. **Restore testado** em ambiente separado, com tempo medido, não estimado.
4. **Segredo fora do backup público:** dado sensível criptografado e chave guardada separada.
5. **Procedimento escrito** de quem restaura, em que ordem, e como valida que voltou de verdade (site, assets e fluxo, não só processo de pé).

Backup é metade do trabalho. Restore provado é a outra metade — e é a que importa no dia ruim.

## Ecossistema

MindCreator, Consulta CNPJ IA, SAP CodeCrew e OniJus em https://codecrew.com.br

— Fernando Olm de Lima, fundador da CodeCrew
