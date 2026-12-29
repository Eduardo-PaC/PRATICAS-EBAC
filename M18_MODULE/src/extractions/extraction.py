# ==================================================================
# MÓDULO 18 - Python E Coleta de Dados
# EBAC - Escola Britânica de Artes Criativas e Tecnologia
# DATASET - https://dadosabertos.bcb.gob.br/dataset/pix
# ==================================================================
# Este script realiza a requisição de API para o Banco Central do Brasil, para acessar os dados de transação de pix e contagem populacional
# através dos dados do IBGE.
# ==================================================================
# Como usar:
# 1. Certifique-se de ter as bibliotecas necessárias instaladas: requests e pandas
# 2. Execute o script para obter os dados da série histórica do PIX por município e salvar em um arquivo CSV.
# ==================================================================

from pathlib import Path            # Manipula caminhos de arquivos e diretórios de forma orientada a objetos e independente do sistema operacional.
import requests as rq               # Realiza requisições HTTP para consumir APIs e acessar recursos da web de forma simples.
import pandas as pd                 # Manipula e analisa dados estruturados por meio de DataFrames e Series.


# ========================================================================================================================================

# URL da API do Banco Central do Brasil em 2025 para obter dados da série histórica do PIX por município.
URL_PIX =(
    "https://olinda.bcb.gov.br/olinda/servico/Pix_DadosAbertos/versao/v1/odata/"
    "TransacoesPixPorMunicipio(DataBase=@DataBase)"
)

# Parâmetros da requisição
PARAMS = {
    "@DataBase": "'202501'",
    "$format": "json",
    "$top": "1000000"
    }

    

# Requisição GET para obter os dados da API do Banco Central do Brasil.
rq_pix = rq.get(URL_PIX, params=PARAMS, timeout=30)
rq_pix.raise_for_status()

# Diretório de saída para salvar o arquivo CSV com os dados brutos
OUTDIR = Path(r"/home/ikaelsama/projetos/EBAC/PRATICAS-EBAC/M18_MODULE/data/raw")
OUTDIR.mkdir(parents=True, exist_ok=True)

# Renomeação do arquivo de saída para "pix_municipio_2025.csv" dentro do diretório de saída
OUTFILE = OUTDIR / "pix_municipio_2025.csv"


# Conversão dos dados da resposta para um DataFrame do pandas
df = pd.DataFrame(rq_pix.json()["value"])
df.to_csv(OUTFILE, index=False, encoding="utf-8-sig")

print("Arquivo CSV salvo em:", OUTFILE)

# ========================================================================================================================================

XLS_URL = ("https://ftp.ibge.gov.br/Estimativas_de_Populacao/Estimativas_2026/POP2026_20261029.xlsx")

rq = rq.get(XLS_URL, stream=True, timeout=60)
rq.raise_for_status()

OUTDIR = Path(r"/home/ikaelsama/projetos/EBAC/PRATICAS-EBAC/M18_MODULE/data/raw")
OUTDIR.mkdir(parents=True, exist_ok=True)

XLS_LOCAL = OUTDIR / "pop_ibge_2025.xls"

with open(XLS_LOCAL, "wb") as f:
    for chunk in rq.iter_content(chunk_size=8192):
        if chunk:
            f.write(chunk)

print("Arquivo salvo em:", XLS_LOCAL)