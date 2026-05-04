import pandas as pd
import math

def normalizar(texto):
    
    if pd.isna(texto):
        return "desconhecido"

    texto = str(texto).strip().lower()

    acentos = {
        'á':'a', 'à':'a', 'ã':'a', 'â':'a',
        'é':'e', 'ê':'e', 'è':'e',
        'í':'i', 'î':'i',
        'ó':'o', 'ô':'o', 'õ':'o',
        'ú':'u', 'û':'u',
        'ç':'c', 'ñ':'n'
    }
    for letra, troca in acentos.items():
        texto = texto.replace(letra, troca)

    resultado = ""
    for caractere in texto:
        if caractere.isalnum():
            resultado += caractere
        else:
            resultado += "_"

    resultado = resultado.strip("_")

    if resultado and resultado[0].isdigit():
        resultado = "n_" + resultado

    return resultado or "desconhecido"


def extrair_ano(valor):
    # A coluna Released_Year às vezes vem como "1994" ou "1994.0", e pegamos só os 4 primeiros
    if pd.isna(valor):
        return 0
    texto = str(valor).strip()
    if len(texto) >= 4 and texto[:4].isdigit():
        return int(texto[:4])
    return 0


def extrair_minutos(valor):
    # A coluna Runtime vem como "142 min" e queremos só o numero
    if pd.isna(valor):
        return 0
    texto = str(valor).strip()
    numero = ""
    for caractere in texto:
        if caractere.isdigit():
            numero += caractere
        else:
            break
    return int(numero) if numero else 0


def extrair_float(valor):
    # Converte pra numero decimal, e retorna 0.0 se não conseguir
    try:
        f = float(valor)
        if math.isnan(f):
            return 0.0
        return f
    except:
        return 0.0


def primeiro_genero(valor):
    # A coluna Genre pode ter vários gêneros: "Action, Drama, Thriller", então pegamos só o primeiro
    if pd.isna(valor):
        return "desconhecido"
    primeiro = str(valor).split(",")[0].strip()
    return normalizar(primeiro)

df = pd.read_csv("imdb_top_1000.csv")
df = df.dropna(subset=['Series_Title', 'IMDB_Rating', 'Director'])

linhas = []
linhas.append("% base de conhecimento - imdb top 1000")
linhas.append("% predicado: filme(titulo, ano, genero, nota_imdb, diretor, ator1, ator2, ator3, duracao_min, meta_score)")
linhas.append("")
linhas.append(":- discontiguous filme/10.")
linhas.append("")

# percorre cada filme do csv e gera um predicado
for _, row in df.iterrows():
    titulo      = normalizar(row.get('Series_Title', ''))
    ano         = extrair_ano(row.get('Released_Year', 0))
    genero      = primeiro_genero(row.get('Genre', ''))
    nota_imdb   = extrair_float(row.get('IMDB_Rating', 0))
    diretor     = normalizar(row.get('Director', ''))
    ator1       = normalizar(row.get('Star1', ''))
    ator2       = normalizar(row.get('Star2', ''))
    ator3       = normalizar(row.get('Star3', ''))
    duracao_min = extrair_minutos(row.get('Runtime', 0))
    meta_score  = extrair_float(row.get('Meta_score', 0))

    linha = f"filme({titulo}, {ano}, {genero}, {nota_imdb}, {diretor}, {ator1}, {ator2}, {ator3}, {duracao_min}, {meta_score})."
    linhas.append(linha)

with open("base_conhecimento.pl", 'w', encoding='utf-8') as f:
    f.write('\n'.join(linhas))

with open("sentencas.pl", 'r', encoding='utf-8') as f:
    sentencas = f.read()

with open("base_conhecimento.pl", 'a', encoding='utf-8') as f:
    f.write('\n\n')
    f.write(sentencas)

print("pronto! arquivo base_conhecimento.pl gerado.")
