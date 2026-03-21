### 🎯 Objetivo do Projeto

Este projeto tem como objetivo construir um pipeline completo de engenharia de dados para coletar, processar e disponibilizar dados de ações da bolsa brasileira (B3).

A proposta é simular um fluxo real de dados, utilizando uma arquitetura de Data Lake na AWS, passando pelas etapas de ingestão, armazenamento, transformação e consulta.

### 🏗️ Arquitetura do Projeto
O pipeline segue o seguinte fluxo:

<img width="1715" height="440" alt="image" src="https://github.com/user-attachments/assets/7c78df1b-7761-4d47-a145-b176a01d7bf3" />

### ⚙️ Como o Projeto Funciona

1. 📥 Ingestão de Dados

A coleta dos dados é feita utilizando Python com a biblioteca yfinance, que acessa dados financeiros diretamente do Yahoo Finance.

O script busca dados de ações com base no ticker (ex: PETR4.SA)
Os dados incluem:
Data
Open, High, Low, Close
Volume

2. ☁️ Armazenamento no S3 (RAW)

Após a coleta, os dados são enviados para o Amazon S3 na camada RAW, que representa os dados brutos.

Os arquivos são salvos no formato Parquet e organizados com particionamento por:

Ticker
Ano
Mês
Dia

Exemplo de estrutura:
```
raw/
  ticker=PETR4.SA/
    year=2026/
      month=03/
        day=04/
          dados.parquet
```
3. ⚙️ Orquestração

Quando novos dados são adicionados ao S3:

O EventBridge detecta o evento
Uma função Lambda é acionada
A Lambda inicia o job de ETL no Glue

Isso permite que o pipeline funcione de forma automatizada.

4. 🔥 Processamento ETL (Glue)

O AWS Glue é responsável por transformar os dados da camada RAW em dados refinados.

Durante o ETL são realizadas as seguintes transformações:

✔ Renomeação de colunas
Close → close_price
Volume → volume_traded
Date → trade_date
✔ Agrupamento e agregação
Média de preço (avg_close_price)
Soma de volume (total_volume)
✔ Cálculos baseados em data

Daily Return

Calcula a variação percentual do preço em relação ao dia anterior

- SMA 7 (Média móvel)
- Média dos últimos 7 dias de preço

### 5. 💾 Armazenamento no S3 (REFINED)

Após o processamento, os dados são salvos na camada REFINED, já tratados e prontos para análise.

Formato:
- Parquet

Particionamento:
- Ticker
- Ano
- Mês
- Dia

6. 🧾 Catalogação

O Glue registra automaticamente os dados no Data Catalog, criando uma tabela que pode ser utilizada por outros serviços.

### 7. 🔍 Consulta com Athena

Os dados podem ser consultados utilizando o Amazon Athena, com SQL diretamente sobre os arquivos no S3.

Exemplo:
```
SELECT * FROM "default"."b3_refined" where ticker = 'PETR4.SA'
```

### 🚀 Tecnologias Utilizadas
- Python
- yfinance
- Amazon S3
- AWS Lambda
- Amazon EventBridge
- AWS Glue
- AWS Glue Data Catalog
- Amazon Athena
