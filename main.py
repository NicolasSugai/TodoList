from tarefa import Tarefa
from persistencia import carregar_tarefas, salvar_tarefas
tarefa1 = Tarefa("Estudar python", "Assistir aulas", "16/12/2025")

print(tarefa1)
print(tarefa1.detalhes())

salvar_tarefas([tarefa1])

tarefas = carregar_tarefas()
print(tarefas[0].detalhes())