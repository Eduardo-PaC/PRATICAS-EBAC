# Escopo do Projeto: M18 - EBAC

**Autor:** Eduardo B. Cavedon
**Data:** dezembro de 2026
**Status:** Concluído (Rascunho | Em andamento | Concluído)
**Stakeholders:** Docente da EBAC responsável pela avaliação do módulo

## Contexto

O Banco Central do Brasil publica dados abertos sobre o Pix por meio da plataforma Olinda. Entre eles está o **estoque de chaves Pix por participante**, que informa quantas chaves cada instituição mantém, por tipo de chave e por natureza do usuário (pessoa física ou jurídica).

Este projeto faz parte do Módulo 18 da EBAC (Python para Dados na Prática) e usa essa base para praticar o ciclo completo de preparação de dados: coletar via API, tratar, validar e salvar em formatos prontos para análise.

## Problema de negócio

Uma análise confiável sobre o estoque de chaves Pix depende de dados coletados de forma **reprodutível** (qualquer pessoa consegue repetir a coleta), **íntegra** (tipos corretos, sem duplicidades inesperadas) e **ética** (fonte oficial, sem dados pessoais). Hoje esse caminho não está documentado nem automatizado.

## Objetivos

**Geral:** construir um fluxo documentado que leve os dados do estoque de chaves Pix da API do Banco Central até arquivos tratados e validados.

**Específicos:**

1. Extrair a base `ChavesPix` pela API do Banco Central e salvar o dado bruto em `data/raw`.
2. Aplicar ao menos dois tratamentos (renomeação de coluna e conversão de tipo).
3. Validar o resultado com evidências: tipos, formato da tabela, valores nulos e duplicidades.
4. Salvar os dados tratados em CSV e Parquet em `data/processed`.
5. Registrar os riscos legais e éticos da coleta de dados e justificar a escolha da API em vez de scraping.

## Fora do escopo

- Modelagem preditiva ou estatística avançada.
- Web scraping (a fonte oferece API oficial).
- Coleta de dados pessoais.
- Cruzamento com dados do IBGE (previsto como próximo passo).

## Perguntas específicas

Perguntas que a base tratada deve permitir responder na etapa de análise:

1. Quais instituições concentram o maior número de chaves Pix?
2. Como as chaves se distribuem entre CPF, CNPJ, Celular, e-mail e Aleatória?
3. Qual a proporção entre chaves de pessoa física e de pessoa jurídica?
4. Como o estoque evolui entre as datas de referência disponíveis na base?
5. Como as chaves se distribuem entre os segmentos institucionais?
Como as chaves se distribuem entre CPF, CNPJ, Celular, e-mail e Aleatória?
## KPIs

| Indicador                      | Definição                                                      | Como medir                                      |
| ------------------------------ | -------------------------------------------------------------- | ----------------------------------------------- |
| Total de chaves                | Soma de `qtdChaves` por data de referência                     | `groupby("Data")["qtdChaves"].sum()`            |
| Concentração nas 5 maiores     | Chaves das 5 instituições com mais chaves, dividido pelo total | Soma por `Nome`, ordenada e dividida pelo total |
| Proporção PF/PJ                | Chaves de PF (ou PJ) dividido pelo total                       | Soma de `qtdChaves` por `PF/PJ`                 |
| Distribuição por tipo de chave | Participação de cada `TipoChave` no total                      | Soma de `qtdChaves` por `TipoChave`             |
| Completude                     | Percentual de valores nulos por coluna                         | `df.isna().mean() * 100`                        | 
| Duplicidades                   | Número de linhas duplicadas                                    | `df.duplicated().sum()`                         |
| Reprodutibilidade              | O notebook roda do início ao fim sem erro                      | *Restart & Run All*                             |

## Metodologia

1. **Extração:** requisição `GET` à API Olinda com `timeout` e checagem de status HTTP.
2. **Conversão:** resposta JSON para `DataFrame` (pandas) e gravação do bruto em CSV (`utf-8-sig`).
3. **Tratamento:** renomeação de `NaturezaUsuario` para `PF/PJ` e conversão de `Data` para `datetime`.
4. **Validação:** conferência de tipos, formato (linhas e colunas), nulos e duplicidades.
5. **Exportação:** gravação em CSV e Parquet na pasta de dados processados.
6. **Documentação:** README, este escopo e as decisões técnicas registradas no repositório.

## Premissas e limitações

- Os dados são **agregados por instituição**; não permitem identificar pessoas.
- Cada data de referência corresponde a um retrato do estoque (último dia do mês).
- A base é atualizada pelo Banco Central, então os totais mudam entre execuções.
- A extração depende da disponibilidade da API.

## Entregáveis

| Entregável | Formato | Prazo |
| ---------- | ------- | ----- |
| Notebook final (`pratique_ibge_bcb.ipynb`) | Jupyter Notebook | Conforme cronograma da EBAC |
| Dados brutos (`bcb_tabela.csv`) | CSV | Conforme cronograma da EBAC |
| Dados tratados (`dados_tratados.csv`) | CSV | Conforme cronograma da EBAC |
| Dados tratados (`dados_tratados.parquet`) | Parquet | Conforme cronograma da EBAC |
| Documentação (`README.md` e `project_scope.md`) | Markdown | Conforme cronograma da EBAC |

