# Knowledge Engine — IMDB Top 1000

Projeto de Lógica e Matemática Discreta (2026/1) — Insper.

O objetivo é construir uma base de conhecimento em Prolog usando o dataset do IMDB Top 1000 e responder perguntas usando Lógica de Primeira Ordem.

Dataset: https://www.kaggle.com/datasets/harshitshankhdhar/imdb-dataset-of-top-1000-movies-and-tv-shows

---

## Arquivos

- `etl.py` — lê o CSV e gera a base Prolog
- `sentencas.pl` — as regras e perguntas em Prolog
- `imdb_top_1000.csv` — o dataset original (baixar do Kaggle)
- `base_conhecimento.pl` — gerado automaticamente pelo etl.py (não editar)

---

## Como rodar

**1. Instalar dependência:**
```
pip install pandas
```

**2. Baixar o dataset do Kaggle e colocar na mesma pasta que o etl.py**

**3. Rodar o ETL:**
```
python etl.py
```

O ETL lê o CSV, converte cada filme em um predicado Prolog e junta com as sentenças do `sentencas.pl`. O resultado é o arquivo `base_conhecimento.pl`.

**4. Testar no SWISH:**

Acesse https://swish.swi-prolog.org, crie um novo programa, cole o conteúdo do `base_conhecimento.pl` na área **Program** e use as queries abaixo na área **Query**.

---

## O Predicado

```prolog
filme(titulo, ano, genero, nota_imdb, diretor, ator1, ator2, ator3, duracao_min, meta_score).
```

Foram selecionados 10 campos do dataset original, misturando campos de texto e numéricos. O gênero usa só o primeiro valor da coluna, já que ela pode ter vários separados por vírgula.

Exemplo:
```prolog
filme(the_shawshank_redemption, 1994, drama, 9.3, frank_darabont, tim_robbins, morgan_freeman, bob_gunton, 142, 80.0).
```

---

## Perguntas

### Pergunta 1 — Filmes com nota IMDB acima de X

```prolog
?- filmes_acima_de(8.5, Lista).
```

Lista todos os filmes com nota acima do valor passado, ordenados do maior pro menor. Usa `findall` para coletar todos os filmes que passam no filtro, `msort` para ordenar e `reverse` para inverter.

### Pergunta 2 — Ranking de diretores por média de nota IMDB

```prolog
?- ranking_diretores(Ranking).
```

Calcula a média de nota IMDB de cada diretor e monta um ranking. Só entram diretores com pelo menos 2 filmes na lista, para não distorcer o resultado com um único filme de nota alta. Usa o predicado auxiliar `media_diretor/3` com `findall`, média aritmética e `setof` para ordenar.

### Pergunta 3 — Atores com mais aparições no Top 1000

```prolog
?- ranking_atores(Ranking).
```

Conta em quantos filmes cada ator aparece, somando as três posições do elenco (ator1, ator2, ator3). Para isso foi criado o predicado auxiliar `aparicao/2`, com três cláusulas — uma para cada posição. Depois `findall` coleta os filmes, `sort` remove duplicatas e `setof` monta o ranking.

### Bônus — Gênero com maior média de Meta_score

```prolog
?- ranking_generos(Ranking).
```

Calcula a média do Meta_score por gênero. Filmes sem Meta_score são ignorados. Só entram gêneros com pelo menos 3 filmes.
