IT Asset Management Core
Sistema de gestão de ativos de TI desenvolvido para aplicar os pilares fundamentais da Programação Orientada a Objetos (POO) utilizando Python. O projeto simula o controle de manutenção preventiva de hardwares em um ambiente de laboratório.

🛠️ Tecnologias Utilizadas
Python 3.14+

Módulo ABC (Abstract Base Classes) para abstração de contratos.

Venv para isolamento de ambiente.

🏗️ Arquitetura e Conceitos de POO
O projeto foi estruturado para demonstrar o domínio dos seguintes conceitos:

Abstração: Criação de uma classe base Equipamento que define o comportamento obrigatório para qualquer ativo de hardware, impedindo instâncias incompletas.

Herança: Classes especializadas (Computador e Roteador) que herdam propriedades da classe pai e adicionam características específicas (memória, processador, frequência).

Polimorfismo: Implementação do método executar_manutencao que se comporta de maneira diferente para cada tipo de equipamento, permitindo que o sistema seja expandido para novos hardwares sem alterar a lógica central.

Encapsulamento: Uso de atributos protegidos (_ligado) e decoradores @property para gerenciar o estado interno e regras de negócio, como a verificação automática de necessidade de upgrade.

Composição: A classe Laboratorio gerencia uma coleção de instâncias de Equipamento, demonstrando a relação de "tem um" entre objetos.

📁 Estrutura do Projeto

lab-manager-core/
│
├── laboratorio/
│   ├── __init__.py
│   ├── laboratorio.py  # Lógica de composição e gestão
│   └── models.py       # Definição das classes e abstrações
│
├── main.py             # Script de execução e testes
└── README.md

🚀 Como Executar

Clone o repositório:
git clone https://github.com/seu-usuario/lab-manager-core.git

Acesse a pasta do projeto:
cd lab-manager-core

Execute o script principal:
python main.py

📋 Exemplo de Saída
O sistema processa os ativos e gera um relatório de manutenção e status de hardware:

Cadastro automatizado de patrimônios.

Execução de rotinas específicas (limpeza de cache para roteadores, defrag para PCs).

Alerta de upgrade baseado em regras de hardware (Memória <= 4GB ou Núcleos < 8).

Desenvolvido por Arthur  - Estudante de Engenharia de Software.