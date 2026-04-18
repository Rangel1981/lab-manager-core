from abc import ABC, abstractmethod

class Equipamento(ABC):
    def __init__(self, patrimonio, marca):
        self.patrimonio = patrimonio
        self.marca = marca
        self._ligado = False

    @property
    def status(self):
        return "Ligado" if self._ligado else "Desligado"

    def ligar(self):
        if not self._ligado:
            self._ligado = True
            print(f"Ativo {self.patrimonio} ligado com sucesso.")

    @abstractmethod
    def executar_manutencao(self):
        pass

class Computador(Equipamento):
    def __init__(self, patrimonio, marca, memoria, processador):
        super().__init__(patrimonio, marca)
        self.memoria = memoria
        self.processador = processador

    def executar_manutencao(self):
        print(f"Limpando arquivos temporários e desfragmentando disco do patrimonio {self.patrimonio}...")

    @property
    def precisa_upgrade(self):
        return self.memoria <= 4 or self.processador < 8

class Roteador(Equipamento):
    def __init__(self, patrimonio, marca, frequencia):
        super().__init__(patrimonio, marca)
        self.frequencia = frequencia

    def executar_manutencao(self):
        print(f"Reiniciando servicos de rede e limpando cache DNS da marca {self.marca}...")