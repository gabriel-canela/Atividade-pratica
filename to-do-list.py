class TarefaRepository:
    
    def __init__(self):
      self._tarefas = []

    def adicionar (self, titulo):
      self._tarefas.append(titulo)

    def concluir (self, titulo):
    
      for t in self._tarefas:
        
         if t["titulo"] == titulo:
            t["status"] = "Concluído"

    def listar_pendentes(self):
       for t in self._tarefas:
          if t["status"] == "Pendente":
            print (t)


lista_tarefas = TarefaRepository()

lista_tarefas.adicionar({"titulo":"Arrumar a cama", "status": "Pendente"})
lista_tarefas.adicionar({"titulo":"Limpar o quarto","status":"Pendente"})

lista_tarefas.listar_pendentes()

lista_tarefas.concluir("Arrumar a cama")
print ("limpar a cama concluído")#Só pra separar a saída do terminal

lista_tarefas.listar_pendentes()