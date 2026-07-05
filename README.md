# ETL Python + PostgreSQL

Pipeline ETL construído em Python puro com banco de dados 
PostgreSQL containerizado no Docker.

## Tecnologias
- Python 3.14
- PostgreSQL 15
- Docker
- psycopg2
- python-dotenv

## O que faz
- Conecta no PostgreSQL via Docker
- Extrai dados com SQL (JOIN entre tabelas)
- Transforma e agrega por vendedor e região
- Identifica top vendedor
- Exporta relatório em CSV

## Arquitetura