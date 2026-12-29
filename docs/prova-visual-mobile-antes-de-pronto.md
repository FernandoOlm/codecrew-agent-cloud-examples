# Prova visual no mobile antes de declarar pronto

Nota original de engenharia da CodeCrew. Sem dado de cliente e sem resultado inventado.

Teste verde não mostra tela quebrada. Botão fora da área tocável, modal que não fecha no celular, texto sobre imagem ilegível e menu que some numa página interna passam em suíte automatizada e quebram na mão do usuário.

## O que provamos antes de entregar

1. **Caminho completo no aparelho**: do primeiro toque ao resultado persistido, não só a peça isolada.
2. **Mobile e desktop**, tema claro e escuro, nas páginas afetadas e nas vizinhas.
3. **Imagem de divulgação legível no celular**: se o título não lê na largura do telefone, a capa não está pronta.
4. **Menu presente em toda página**: página nova nasce no menu; página interna mantém navegação de volta.
5. **Evidência, não adjetivo**: captura ou leitura da página pública, status dos arquivos que a página carrega e o que ficou pendente, declarado como pendente.

Quem constrói prova o caminho; quem aprova faz teste de qualidade. Inverter essa ordem é transferir depuração para o cliente.

Ecossistema CodeCrew: https://codecrew.com.br

— Fernando Olm de Lima, fundador da CodeCrew
