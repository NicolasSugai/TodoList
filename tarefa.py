from datetime import datetime

class Tarefa:
    def __init__(self, titulo, descricao, data_venc, status="Pendente"):
        self.titulo = titulo
        self.descricao = descricao
        # 30/12/2000
        self.data_venc = datetime.strptime(data_venc, "%d/%m/%Y")
        self.status = status

    def __repr__(self):
        return f"Tarefa(titulo='{self.titulo}', descricao='{self.descricao}',\
               f'data_venc='{self.data_venc}', status='{self.status}')"

    #Funções de data

    def conclusao(self):
        self.status = "Concluída"

    def sit_atraso(self):
        return datetime.now() > self.data_venc and self.status == "Pendente"
    
    # Setter em python (Fins acadêmicos)
    def edit_titulo(self, titulo):
        self.titulo = titulo
    
    def edit_descricai(self, descricao):
        self.descricao = descricao
    
    def edit_data_venc(self, data):
        self.data = datetime.strptime(data, "%d/%m/%Y")

    # 01. Função escrever tarefa
    def detalhes(self):
        status = "Atrasada" if self.sit_atraso() else self.status
        return (f"Título: {self.titulo}\n"
                f"Descrição: {self.descricao}\n"
                f"Data de Vencimento: {self.data_venc.strftime('%d/%m/%Y')}\n"
                f"Status: {self.status}")