from laboratorio.laboratorio import Laboratorio
from laboratorio.models import Computador, Roteador

def executar_sistema():
    lab_juridico = Laboratorio("Setor Juridico")

    pc_secretaria = Computador(patrimonio="JUR-001", marca="Dell", memoria=4, processador=4)
    pc_advogado = Computador(patrimonio="JUR-002", marca="Lenovo", memoria=16, processador=8)
    roteador_wifi = Roteador(patrimonio="NET-050", marca="TP-Link", frequencia="5GHz")

    lab_juridico.adicionar_dispositivo(pc_secretaria)
    lab_juridico.adicionar_dispositivo(pc_advogado)
    lab_juridico.adicionar_dispositivo(roteador_wifi)

    pc_secretaria.ligar()
    roteador_wifi.ligar()

    lab_juridico.executar_revisao_geral()

    print("\n--- Verificacao de Hardware ---")
    for dispositivo in lab_juridico.dispositivos:
        if isinstance(dispositivo, Computador):
            if dispositivo.precisa_upgrade:
                print(f"Status {dispositivo.patrimonio}: Precisa de Upgrade")
            else:
                print(f"Status {dispositivo.patrimonio}: Hardware OK")

if __name__ == "__main__":
    executar_sistema()