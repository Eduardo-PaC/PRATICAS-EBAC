# Módulo 18 - Python para Dados na Prática: Consumo de APIs, Boas Práticas e Coleta Ética.

## Objetivos:

    Reunir scripts e dados para aprender a coletar dados via API, tratar e versionar os dados brutos, salvando os dados prontos para realização da análise.


## Estrutura do Repositório:
    
    - README.md
    - .gitignore
    - requirements.txt


    - data                                              -> Bases de dados.
        - raw                                               -> Dados brutos
        - interim                                           -> Dados sendo manipulados
        - processed                                         -> Dados processados, prontos para análise

    - docs                                              -> Documentos e planejamentos do projeto.
        - project_scope.md                                  -> Problema, Objetivos e Questões a resolver.
        - decisions.md                                      -> Quadro de decisões tomadas durante o projeto (o que e porque)

    - notebooks                                         -> Arquivos ipynb para exploração, limpeza e analise de dados.

    - reports                                           -> Relatórios por etapa e finais do projeto.

    - sql                                               -> Passos realizados em SQL.
        - ddl
        - extraction
        - transformation
        - views

    - src                                               -> Arquivos py para configuração, extração e automatização de tarefas de limpeza.
        extraction.py                                       -> Lê funções (CSV, SQL, API)


## Configurando ambiente:

 - Abra a pasta M18_MODULE no VSCode.

 - Instale as dependências:
    - pip install --upgrade pip
    - pip install -r requirements.txt

 - Rode o script: "python3 src/extraction.py"
 - Salve arquivos prontos em processed, brutos em raw e processando em interim.


## Fluxo de Trabalho:

1. Teste a sessão HTTP localmente (timeout + retries).
2. Faça a chamada na API e salve o JSON bruto em data/raw com timestamp.
3. Gere um arquivo JSON com: fonte, endpoint, params, fetched_at, http_status, nome do arquivo.
4. Transforme o JSON em um DataFrame  (pandas.json_normalize) e faça limpeza mínima.
5. Salve o resultado final em data/processed como CSV.
6. Documente no topo do script: fonte, endpoint, parâmetros e data/hora do download.


## Boas Práticas:

- Sempre usar timeout nas requisições.
- Implementar retries com backoff para erros temporários.
- Salvar raw com timestamp e metadata para reprodutibilidade.
- Não commitar chaves/credenciais (.env e .venv)
- Respeitar rate limits e termos de uso das APIs.
- Evitar coletar dados pessoais; se tiver, anonimize/agrége.


