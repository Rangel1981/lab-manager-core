from laboratorio.models import Equipamento

class Laboratorio:
    def __init__(self, nome):
        self.nome = nome
        self.dispositivos = []

    def adicionar_dispositivo(self, equipamento: Equipamento):
        self.dispositivos.append(equipamento)
        print(f"Sucesso: {equipamento.patrimonio} adicionado ao {self.nome}.")

    def executar_revisao_geral(self):
        print(f"\nIniciando manutencao preventiva no {self.nome}...")
        for dispositivo in self.dispositivos:
            dispositivo.executar_manutencao()
        print("--- Revisao Finalizada ---")