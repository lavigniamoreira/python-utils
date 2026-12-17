# python-utils

Coleção de funções utilitárias em Python desenvolvidas para automação, manipulação de strings e tratamento de dados reutilizáveis em projetos.
O objetivo deste repositório é centralizar soluções recorrentes de forma modular, limpa e bem documentada, evitando a repetição de código (DRY - Don't Repeat Yourself) e servindo como uma caixa de ferramentas para projetos de desenvolvimento e análise de dados.

Estrutura do Projeto

python-utils/
├── texto.py          # Funções para limpeza, remoção de acentos e formatação de strings
├── dados.py          # Funções auxiliares para validação e tratamento de dados (em breve)
├── LICENSE           # Licença MIT
└── README.md         # Documentação do repositório

 Funcionalidades Principais


 Manipulação de Texto (texto.py)

• Limpeza e Normalização: Remoção de espaços extras, acentuação, caracteres especiais e padronização de caixa (maiúsculas/minúsculas).
• Formatação: Ajuste rápido de textos para processamento e comparação.

 Como Usar


1. Clonando o repositório

No terminal, baixe o projeto para a sua máquina:

git clone https://github.com/lavigniamoreira/python-utils.git


2. Importando no seu código

Copie o arquivo desejado (ex: texto.py) para a pasta do seu projeto e importe as funções:

python
from texto import limpar_texto

texto_sujo = "   Olá, Mundo! 123 @#$   "
texto_limpo = limpar_texto(texto_sujo)

print(texto_limpo)


 Tecnologias e Boas Práticas

• Linguagem: Python 3
• Foco: Código limpo (Clean Code), modularização e documentação com Docstrings.

 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.
