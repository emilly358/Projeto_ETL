# 🧵 Projeto: ETL de Moda – Marcas de Roupas

## 🎯 Introdução

Este trabalho foi desenvolvido como parte da disciplina **Tópicos Especiais de Engenharia de Software para Ciência de Dados**.
O objetivo foi aplicar, de forma prática e detalhada, o processo completo de **ETL (Extração, Transformação e Carga)** utilizando dados do universo da **Moda**.

O projeto simula um conjunto de produtos de seis marcas de luxo:

**Miu Miu, Prada, Farm, Chanel, Armani e Louis Vuitton.**

A proposta foi compreender cada etapa do ETL — desde a leitura dos dados até a geração de insights — adotando boas práticas de engenharia de dados e garantindo limpeza, padronização e consistência nas informações.

---

## 🧾 Fonte de Dados

Os dados utilizados estão no arquivo **`dados_moda.csv`**, que contém informações fictícias (mas realistas) relacionadas a produtos de moda dessas marcas.
Cada linha representa um produto, incluindo informações como:

| Coluna              | Descrição                                    |
| ------------------- | -------------------------------------------- |
| **marca**           | Nome da marca do produto                     |
| **produto**         | Nome ou tipo do item                         |
| **categoria**       | Categoria (bolsas, calçados, vestidos, etc.) |
| **preco**           | Preço original                               |
| **moeda**           | Moeda de origem (USD, EUR ou BRL)            |
| **estoque**         | Quantidade disponível                        |
| **avaliacao**       | Avaliação média (1 a 5)                      |
| **data_lancamento** | Data de lançamento                           |
| **pais**            | País de fabricação                           |

---

## ⚙️ Etapas do ETL

### 1️⃣ Extração

Os dados foram carregados para o Python usando a biblioteca **Pandas**:

```python
import pandas as pd
df = pd.read_csv("dados_moda.csv")
```

---

### 2️⃣ Transformação

A etapa de transformação incluiu:

#### 🧩 Padronização de marcas

Garantiu uniformidade entre variações como “giorgio armani” → “Armani”.

#### 💱 Conversão de moedas

Todos os preços foram convertidos para **BRL (Reais)** usando taxas definidas:

```python
taxas = {"USD": 6.0, "EUR": 6.5, "BRL": 1.0}
df["preco_brl"] = df.apply(lambda r: r["preco"] * taxas[str(r["moeda"]).upper()], axis=1)
```

#### 🧹 Limpeza de dados

* Conversão e filtragem de datas
* Remoção de linhas sem preço
* Estoque nulo tratado como zero

#### 📉 Tratamento de outliers

Aplicação do método **IQR**, por marca, para evitar distorções.

#### 💰 Cálculo de receita potencial

Criada nova coluna multiplicando **preço ajustado × estoque**.

---

### 3️⃣ Carga

O dataset final foi salvo em:

```python
df.to_csv("dados_moda_tratados.csv", index=False, encoding="utf-8")
```

Esse arquivo já está limpo e padronizado, pronto para análise ou visualização.

---

## 📊 Resultados

### 🔸 Resumo por marca

A tabela abaixo apresenta os principais indicadores por marca (formatada em Markdown):

| Marca             | Produtos | Preço Médio (R$) | Estoque Total | Avaliação Média | Receita Potencial (R$) |
| ----------------- | -------- | ---------------- | ------------- | --------------- | ---------------------- |
| **Armani**        | 8        | 5.004,01         | 187           | 4,36            | 1.010.088,48           |
| **Chanel**        | 8        | 5.823,37         | 199           | 4,56            | 1.255.948,30           |
| **Farm**          | 7        | 4.512,78         | 231           | 4,49            | 1.099.800,54           |
| **Louis Vuitton** | 8        | 3.393,80         | 180           | 4,12            | 678.931,56             |
| **Miu Miu**       | 8        | 3.021,55         | 150           | 4,50            | 490.613,05             |
| **Prada**         | 7        | 6.520,50         | 194           | 4,53            | 1.246.547,38           |

Essa visão permite comparar preços, avaliações e potencial de receita entre as marcas.

---

## 💬 Reflexões pessoais

Durante o desenvolvimento, pude perceber a importância de cada etapa do ETL.
A padronização das marcas evitou duplicidades e inconsistências.
O tratamento de outliers trouxe maior fidelidade aos valores médios.
Ferramentas como Pandas e Tabulate facilitaram a organização, análise e apresentação dos dados.

Mesmo sendo um dataset simulado, os padrões encontrados são semelhantes aos comportamentos reais do mercado de moda.

---

## 💻 Tecnologias utilizadas

* **Python 3.10+**
* **Pandas** – manipulação e limpeza de dados
* **Tabulate** – exibição formatada de tabelas
* **CSV** – formato de armazenamento
* **VS Code** – ambiente de desenvolvimento
* **GitHub** – versionamento e publicação

---

## 🧰 Estrutura do projeto

```
projeto-etl-moda/
├─ dados_moda.csv
├─ etl_moda.py
├─ dados_moda_tratados.csv
└─ README.md
```

---

## 🚀 Como executar o projeto

1. No VS Code, instale as bibliotecas necessárias:

   ```bash
   pip install pandas tabulate
   ```

2. Certifique-se de que `dados_moda.csv` e `etl_moda.py` estão na mesma pasta.

3. Execute o script:

   ```bash
   python etl_moda.py
   ```

4. O terminal exibirá a tabela resumo formatada e gerará o arquivo `dados_moda_tratados.csv`.

---

## 📺 Sugestão de apresentação

**Duração:** 3 a 4 minutos

1. **Introdução** → contexto e objetivo
2. **ETL** → explicação das etapas
3. **Transformações** → o que foi tratado
4. **Resultados** → resumo por marca
5. **Reflexões** → aprendizados
6. **Encerramento** → conclusão geral

---

## Conclusão

Esse projeto mostra, na prática, como o processo de ETL é essencial para transformar dados brutos em informações úteis.
A combinação entre limpeza, padronização, cálculos e apresentação visual permite gerar insights confiáveis, especialmente em áreas como o mercado de moda.

Aprendi a importância da consistência, das boas práticas e da automação no tratamento de dados.

---

## 👤 Autora

**Emilly Morais Bulcão**
🔗 LinkedIn: [linkedin.com/in/emilly-morais-bulcão-1a17bb2b2](http://linkedin.com/in/emilly-morais-bulc%C3%A3o-1a17bb2b2/)
📅 **Data:** 27 de novembro de 2025