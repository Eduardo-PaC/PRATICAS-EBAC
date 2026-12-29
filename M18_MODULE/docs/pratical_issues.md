
# Questões Práticas:

1. Qual a importância do webscraping no ambiente de trabalho?
2. Quais são os principais riscos legais e éticos envolvidos? (incluindo termos de uso, direitos autorais e LGPD), além de duas maneiras práticas de mitigá-los.
3. Quais são as diferenças entre uma rquisição feita via API e uma requisição sem API, e qual a abordagem mais adequada? Justifique.

# Respostas:

1. É a forma de transformar as informações publicadas em dados para análise quando não existe uma API ou Arquivo para baixar. Apesar de ser uma segunda opção, é a melhor que temos quando não há API.

2. Riscos Legais:
    a. Termos de Uso: Diversos sites proíbem a coleta automatizada, temos como exemplo as redes sociais que vetam-na veementemente, ignorar isso configura violação de contrato.
    b. Direitos Autorais: Mesmo dados públicos podem ser protegidos por direitos autorais, como artigos, vídeos e designs. Copiar e republicar é arriscado e cabe processo.
    c01. LGPD: O scraping não é por si só ilícito, porém a coleta genérica e indiscriminada pode acabar por violar o princípio da necessidade. Mesmo dados pessoais públicos seguem sujeitos às regras de proteção de dados e sua coleta deve considerar a finalidade de sua divulgação.

[Formas de Mitigar os Riscos]
    - Verificar antes de coletar e coletar com educação: Primeiro sempre devemos procurar para garantir que não há API ou Arquivo Oficial. Ler os termos de uso e o robots.txt. Se identificar no User-Agent. Colocar pausas entre as repetições com (time.sleep).
    - Minimizar os dados pessoais: Coletar apenas as colunas necessárias, evitando CPFs e Contatos Pessoais. Documente a finalidade e a base legal, descartando o que for desnecessário.

3. API x Scraping

| Categoria      | API                                | Scraping                                                     |
| -------------- | ---------------------------------- | ------------------------------------------------------------ |
| Origem         | Canal Oficial, feito para máquinas | Página feita para pessoas lerem                              |
| Formato        | Estruturado (JSON, CSV)            | HTML bagunçado                                               |
| Estabilidade   | Layout controlado e estável        | Layout variável, quebra a requisição                         |
| Risco Jurídico | Baixo, uso previsto e documentado  | Alto, suscetível a termos de uso, direitos autorais e a LGPD |


