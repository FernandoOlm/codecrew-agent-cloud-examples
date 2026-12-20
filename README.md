# CodeCrew / Agent Cloud — exemplos de agentes sob medida (MCP)

Exemplos públicos e seguros de como a [CodeCrew](https://codecrew.com.br/)
constrói **agentes de IA especialistas sob medida** para processos de
empresa: orquestração via **MCP**, ferramentas oficiais com escopo,
confirmação humana no que é crítico, auditoria e isolamento por cliente —
implantação, suporte e evolução mensal.

> Documentação e exemplos fictícios (MIT). Sem código de produto, sem dado
> de cliente, sem credencial.

## Manifesto técnico (resumo)

1. **Ferramenta oficial, não atalho** — agente opera pela API/MCP do
   sistema, nunca por acesso direto a banco.
2. **Humano decide o crítico** — dinheiro, fiscal, jurídico e produção
   passam por confirmação.
3. **Prova end-to-end** — caminho completo do usuário testado antes de
   declarar pronto.
4. **Isolamento e auditoria** — cada cliente no seu escopo; toda ação
   relevante registrada e revogável.

## Exemplos

- [`examples/orquestracao_mock.py`](examples/orquestracao_mock.py) — fluxo
  fictício triagem → especialista → confirmação humana → execução →
  registro, sem chamar serviço nenhum.
- [`examples/desenho-de-agente.md`](examples/desenho-de-agente.md) — modelo
  de desenho: problema, ferramentas, limites, critérios de aceite.
- [`docs/seguranca-e-limites.md`](docs/seguranca-e-limites.md)

## Ecossistema

Consulta CNPJ IA · MindCreator · SAP CodeCrew (SD, Vistex, Reforma
Tributária) · OniJus — índice:
https://github.com/FernandoOlm/codecrew-solucoes-ia-mcp-api ·
Contato: atendimento@codecrew.com.br
