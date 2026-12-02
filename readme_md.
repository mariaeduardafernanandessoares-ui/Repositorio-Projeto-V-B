# 🦋 Monitoramento de Escuta Social & Tendências (Bluesky)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Apache Hadoop](https://img.shields.io/badge/Apache%20Hadoop-HDFS-66CCFF?style=for-the-badge&logo=apachehadoop&logoColor=black)
![Apache Hive](https://img.shields.io/badge/Apache%20Hive-HiveQL-FDEE21?style=for-the-badge&logo=apachehive&logoColor=black)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)

Solução computacional de **Inteligência de Mercado e Escuta Social** desenvolvida no âmbito do **Projeto Integrador V-B (Extensionista)** do curso de **Big Data e Inteligência Artificial** da **Pontifícia Universidade Católica de Goiás (PUC Goiás)**.

* **Aluna:** Maria Eduarda Fernandes Soares
* **Docente Responsável:** Prof. Thalles Bruno Gonçalves Nery dos Santos
* **Organização Parceira:** Bernadete Coelho Serviços Educacionais (MEI)

---

## 🎯 Sobre o Projeto

Dando continuidade ao rastreamento de portais tradicionais desenvolvido na etapa anterior (PI V-A), este projeto avança para o monitoramento de **mídias sociais** utilizando arquitetura de Big Data. 

O sistema automatiza a coleta de postagens públicas na rede social descentralizada **Bluesky** (via API oficial aberta), estrutura o armazenamento seguindo a hierarquia do **Apache Hadoop (HDFS)**, executa consultas analíticas em **Apache Hive (HiveQL)** e apresenta os indicadores em um painel interativo no **Streamlit** para apoiar a tomada de decisão editorial e exercícios pedagógicos de jornalismo de dados.

---

## 🏗️ Arquitetura da Solução

O pipeline foi desenhado em quatro camadas desacopladas utilizando tecnologias gratuitas e de código aberto:

1. **Ingestão e Tratamento (`coletor_bluesky.py`):** Conexão autenticada via `atproto` (AT Protocol), coleta de publicações públicas em português, limpeza de caracteres e classificação léxica por eixo temático e polaridade (Crítico, Neutro e Positivo).
2. **Armazenamento Distribuído (`HDFS`):** Organização dos registros estruturados no diretório padrão `/user/hadoop/bluesky_dados/`.
3. **Processamento Analítico (`analise_bluesky.hql` e `processador_hive_local.py`):** Modelagem de *External Table* (`posts_bluesky`) e execução das **5 consultas HiveQL obrigatórias**, exportando tabelas agregadas para consumo da camada visual.
4. **Visualização e Data Storytelling (`app_escuta_social.py`):** Painel interativo construído com Streamlit e Plotly Express exibindo KPIs executivos, distribuição temática, evolução temporal e radar de pautas virais.

---

## 📂 Estrutura do Repositório

```text
Projeto-V-B/
├── coletor_bluesky.py          # Script de coleta na API pública do Bluesky e classificação PLN
├── analise_bluesky.hql         # DDL (External Table) e as 5 consultas analíticas em HiveQL
├── processador_hive_local.py   # Orquestrador local que simula a ingestão HDFS e executa as queries
├── app_escuta_social.py        # Aplicação web do Dashboard Analítico em Streamlit
├── .gitignore                  # Isolamento de datasets brutos (.csv) e pastas locais de dados
└── README.md                   # Documentação técnica do projeto
```

> **Nota de Governança e Conformidade:** Em respeito à LGPD, aos termos de uso das plataformas e às diretrizes da disciplina, **nenhum dataset bruto ou arquivo `.csv` contendo dados coletados é versionado neste repositório**.

---

## 📊 As 5 Consultas Analíticas (HiveQL)

Toda a carga de agregação é processada pela camada analítica antes da visualização:

1. **Volume e Engajamento por Eixo Temático:** Contabiliza o total de postagens e o engajamento acumulado/médio por categoria.
2. **Distribuição de Polaridade por Eixo:** Cruza os temas debatidos com o enquadramento emocional (Crítico, Neutro, Positivo).
3. **Radar de Pautas (Top 10 Viralidade):** Ordena as publicações de maior repercussão imediata para apuração jornalística.
4. **Evolução Temporal das Discussões:** Agrupa o volume diário de postagens e respostas para identificar eventos disparadores.
5. **Ranking de Perfis Mais Ativos:** Mapeia autores recorrentes (`HAVING COUNT(post_id) > 1`) e seu impacto acumulado.

---

## 🚀 Como Executar Localmente

### 1. Pré-requisitos
Certifique-se de ter o **Python 3.10+** instalado e instale as dependências do projeto:

```bash
pip install atproto pandas streamlit plotly
```

### 2. Configurar Credenciais do Bluesky
No arquivo `coletor_bluesky.py`, insira o seu *handle* e uma *App Password* gerada nas configurações da sua conta gratuita no Bluesky:

```python
BLUESKY_HANDLE = "seu-usuario.bsky.social"
BLUESKY_APP_PASSWORD = "sua-senha-de-app"
```

### 3. Executar o Pipeline Completo

**Passo 1 — Coletar e tratar os dados:**
```bash
python coletor_bluesky.py
```

**Passo 2 — Organizar no HDFS simulado e executar as 5 consultas HiveQL:**
```bash
python processador_hive_local.py
```

**Passo 3 — Iniciar o Dashboard no navegador:**
```bash
streamlit run app_escuta_social.py
```

---

## 📄 Licença

Este projeto está sob a licença MIT. Consulte o arquivo `LICENSE` para mais detalhes.
