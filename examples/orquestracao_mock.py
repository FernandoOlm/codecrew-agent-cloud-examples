"""Orquestração fictícia de agentes (mock, sem chamadas externas).

Demonstra: triagem -> especialista -> confirmação humana em ação crítica
-> execução -> registro de auditoria.
"""
def executar(tarefa: dict, aprovado_por_humano: bool) -> dict:
    trilha = [f"triagem: {tarefa['tipo']}"]
    trilha.append(f"especialista: {tarefa['especialista']}")
    if tarefa.get("critica") and not aprovado_por_humano:
        return {"status": "aguardando_confirmacao_humana", "trilha": trilha}
    trilha.append("execucao: concluida (mock)")
    trilha.append("auditoria: registrada")
    return {"status": "concluida", "trilha": trilha}

if __name__ == "__main__":
    tarefa = {"tipo": "cobranca-exemplo", "especialista": "agente-financeiro",
              "critica": True}
    print(executar(tarefa, aprovado_por_humano=False))
    print(executar(tarefa, aprovado_por_humano=True))
