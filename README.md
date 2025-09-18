📊 Data Insights RAG Platform

Plataforma de ETL + RAG + Multiagentes de IA para consulta e geração de relatórios inteligentes, construída com Python, Flask, LangGraph e um stack de observabilidade completo.

Este projeto utiliza dados em CSV como fonte principal, mostrando a construção de pipelines de dados, mecanismos de busca semântica e agentes inteligentes integrados a uma API documentada e conteinerizada.

⚙️ Arquitetura
flowchart TD
    A[CSV] --> B[ETL: Pandas/PySpark]
    B --> C[(Data Lake - Parquet)]
    C --> D[RAG: Indexação em Chroma/Pinecone]
    D --> E[LangGraph Multiagentes]
    E --> F[API Flask + Swagger]
    E --> H[Observabilidade: MLFlow, TruLens, OpenTelemetry, Grafana]

🛠️ Stack Tecnológico
ETL & Dados

Pandas, PySpark, PyArrow

RAG & IA

LangChain, LangGraph

ChromaDB, Pinecone

Sentence-Transformers, OpenAI

Multiagentes

Text2SQL (SQLAlchemy + LangChain Experimental)

DuckDuckGo Search / Tavily

API & Infra

Flask + Swagger (flasgger)

Docker + docker-compose

Observabilidade

MLFlow (tracking)

TruLens (avaliação de RAG)

OpenTelemetry + Grafana

Qualidade

Pytest + pytest-cov

Black, Flake8, Pydocstyle

📂 Estrutura do Projeto
etl/              -> Pipelines ETL (extract, transform, load)
rag/              -> RAG: indexação, retrieval, chunking
agents/           -> Multiagentes: sumarização, SQL, busca externa
api/              -> API Flask + rotas + Swagger
monitoring/       -> MLFlow, TruLens, OpenTelemetry
tests/            -> Testes unitários (pytest)
docker/           -> Dockerfile e docker-compose
data/             -> Dados brutos e processados (exemplo CSV)
notebooks/        -> Protótipos e explorações

🚀 Como Rodar
1. Clone o repositório
git clone https://github.com/seu-usuario/data-insights-rag-platform.git
cd data-insights-rag-platform

2. Crie e ative um ambiente virtual
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

3. Instale as dependências
pip install -r requirements.txt

4. Configure variáveis de ambiente

Crie um arquivo .env na raiz:

OPENAI_API_KEY=your_api_key
PINECONE_API_KEY=your_api_key

5. Suba a stack com Docker (API + DB + Grafana + MLFlow)
docker-compose up --build

6. Acesse

API: http://localhost:5000

Swagger: http://localhost:5000/apidocs

Grafana: http://localhost:3000

MLFlow: http://localhost:5001

✅ Funcionalidades

 Pipeline ETL a partir de arquivos CSV

 Indexação de documentos em base vetorial (Chroma/Pinecone)

 Sistema de busca semântica (RAG)

 Multiagentes (sumarização, Text2SQL, busca web)

 API REST (Flask) com documentação Swagger

 Conteinerização com Docker

 Observabilidade (MLFlow, TruLens, OpenTelemetry, Grafana)

 Testes unitários + cobertura

🧪 Testes
pytest --cov=.

🧑‍💻 Autor

Projeto desenvolvido por Matheus — portfólio de Engenharia de Dados + IA.
Conecta comigo no LinkedIn
.