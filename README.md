# Explorando IA Generativa em um Pipeline de ETL com Python

Este repositório contém a minha resolução para o desafio de projeto "Explorando IA Generativa em um Pipeline de ETL com Python" da DIO (Santander Dev Week).

## 🎯 Objetivo do Desafio

O objetivo principal é construir um pipeline **ETL (Extração, Transformação e Carregamento)** simples. Devido a possíveis instabilidades na API original da Santander Dev Week, optei por implementar a **Alternativa 2**, utilizando um arquivo CSV local para simular a extração e o carregamento dos dados. Isso permite focar no fluxo dos dados e na lógica de programação com Python.

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **Pandas**: Para manipulação e análise de dados (arquivos CSV).
- *IA Generativa Simulada*: Para fins de demonstração do fluxo de transformação sem depender de chaves de API externas, foi criada uma função que simula a resposta de uma IA (como OpenAI ou Gemini) para gerar dicas de investimento personalizadas.

## 🔄 Entendendo o Fluxo do Projeto

1. **Extract (Extração):**
   - Os dados dos clientes (ID, Nome, Conta, Cartão) são extraídos de um arquivo local chamado `users.csv`.
   - Utilizei a biblioteca Pandas para ler esse arquivo e convertê-lo em um DataFrame.

2. **Transform (Transformação):**
   - Com os dados em mãos, a etapa de transformação aplica uma lógica de negócio.
   - Para cada cliente, é gerada uma mensagem de marketing personalizada oferecendo dicas de investimento. Aqui ocorre a simulação da integração com a IA Generativa.

3. **Load (Carregamento):**
   - O DataFrame, agora enriquecido com a nova coluna `Mensagem_Marketing`, é salvo em um novo arquivo chamado `users_enriched.csv`.
   - Os dados estão prontos para serem consumidos por outras áreas (como o time de marketing).

## 🚀 Como Executar

1. Certifique-se de ter o Python e o Pandas instalados. Se precisar instalar o Pandas, rode:
   ```bash
   pip install -r requirements.txt
   ```
2. Execute o script Python:
   ```bash
   python etl_pipeline.py
   ```
3. O script lerá o `users.csv` e gerará o `users_enriched.csv` na mesma pasta.

## 📁 Estrutura de Arquivos

- `users.csv`: Arquivo de origem (dados de extração).
- `etl_pipeline.py`: Script contendo a lógica principal do pipeline.
- `users_enriched.csv`: (Gerado após execução) Arquivo de destino com as mensagens geradas.
- `requirements.txt`: Dependências do projeto.
