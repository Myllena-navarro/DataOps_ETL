# 📊 ETL Batch Pipeline — E-commerce Data Simulation

## 🚀 Descrição

Este projeto implementa um pipeline ETL (Extract, Transform, Load) em batch para simular o processamento de dados de um e-commerce.

O objetivo é gerar dados sintéticos, realizar transformações e carregar os dados em uma base analítica local utilizando DuckDB.

---

## 🧠 Arquitetura do Pipeline

O pipeline segue as seguintes etapas:

### 1. Extração

Leitura de arquivos CSV gerados com dados fictícios:

* customers.csv
* products.csv
* orders.csv
* order_items.csv

### 2. Transformação

* Ajuste de tipos de dados
* Tratamento de valores nulos
* Cálculo de valor total por item
* Junção entre tabelas
* Criação de base consolidada

### 3. Carga

* Persistência dos dados no banco analítico DuckDB
* Organização em camadas:

  * raw (dados brutos)
  * trusted (dados tratados)
  * analytics (dados prontos para análise)

---

## 🛠️ Tecnologias utilizadas

* Python 3.12
* pandas
* Faker
* DuckDB
* python-dotenv

---

## 📁 Estrutura do projeto

```
etl-batch-lab/
├── data/
│   ├── raw/
│   └── processed/
├── app/
│   ├── generate_data.py
│   ├── etl_pipeline.py
│   └── queries.py
├── .venv
├── requirements.txt
└── README.md
```

---

## ⚙️ Configuração do ambiente

### 1. Criar ambiente virtual

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

### 2. Instalar dependências

```bash
pip install -r requirements.txt
```

---

## 🧪 Geração de dados

```bash
python app/generate_data.py
```

Arquivos gerados:

* 3.000 customers
* 300 products
* 10.000 orders
* 20.000 order_items

---

## 🔄 Execução do pipeline

```bash
python app/etl_pipeline.py
```

O pipeline realiza:

* validação de schema
* validação de tipos
* validação de qualidade dos dados
* transformação
* carga no DuckDB

---

## 💾 Banco de dados

Os dados são armazenados em:

```
data/warehouse.db
```

Tabelas criadas:

* raw
* trusted
* analytics

---

## 📊 Consultas analíticas

Execute:

```bash
python app/queries.py
```

Consultas disponíveis:

* Faturamento total por mês
* Faturamento por categoria
* Quantidade de pedidos por estado
* Ticket médio por cliente
* Top 10 produtos mais vendidos

---

## 🧾 Logs

O pipeline possui logs para acompanhamento da execução:

* início e fim do processo
* etapas de transformação
* validação de dados
* erros

---

## 🧪 Validação de dados

Foram implementadas validações para:

* presença de colunas obrigatórias
* tipos de dados corretos
* valores nulos
* valores inválidos (ex: quantidade <= 0)

---

## 🎯 Objetivos alcançados

* Geração de dados sintéticos em escala
* Implementação de pipeline ETL batch
* Modelagem em camadas (raw → trusted → analytics)
* Persistência em banco analítico local
* Execução de consultas analíticas

---

## ⚠️ Melhorias futuras

* Particionamento por data
* Idempotência
* Reprocessamento de dados
* Versionamento de datasets
* Orquestração do pipeline

---

## 👩‍💻 Autora

Projeto desenvolvido por Myllena Navarro Lins como prática de Engenharia de Dados / DataOps.

---
