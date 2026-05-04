
% Um ator pode estar em tres posições diferentes no predicado filme, então criei o predicado aparicao pra contar independente da posição
    aparicao(Ator, Titulo) :- filme(Titulo, _, _, _, _, Ator, _, _, _, _).
    aparicao(Ator, Titulo) :- filme(Titulo, _, _, _, _, _, Ator, _, _, _).
    aparicao(Ator, Titulo) :- filme(Titulo, _, _, _, _, _, _, Ator, _, _).


% pergunta 1: quais filmes têm nota imdb acima de X?
    filmes_acima_de(X, Lista) :-
        findall(Nota-Titulo, (filme(Titulo, _, _, Nota, _, _, _, _, _, _), Nota > X), Pares),
        msort(Pares, Ordenado),
        reverse(Ordenado, Lista).


% pergunta 2: qual diretor tem a maior media de nota imdb?
    media_diretor(Diretor, Media, Qtd) :-
        filme(_, _, _, _, Diretor, _, _, _, _, _),
        findall(Nota, filme(_, _, _, Nota, Diretor, _, _, _, _, _), Notas),
        length(Notas, Qtd),
        Qtd >= 2,
        sum_list(Notas, Soma),
        Media is Soma / Qtd.

    ranking_diretores(Ranking) :-
        setof(Media-Diretor, media_diretor(Diretor, Media, Qtd), ListaOrd),
        reverse(ListaOrd, Ranking).


% pergunta 3: quais atores aparecem em mais filmes do top 1000?
    contagem_aparicoes(Ator, Contagem) :-
        aparicao(Ator, _),
        findall(T, aparicao(Ator, T), Titulos),
        sort(Titulos, Unicos),
        length(Unicos, Contagem).

    ranking_atores(Ranking) :-
        setof(Contagem-Ator, contagem_aparicoes(Ator, Contagem), ListaOrd),
        reverse(ListaOrd, Ranking).


% bonus: qual gênero tem a maior media de meta_score?
    media_genero(Genero, Media, Qtd) :-
        filme(_, _, Genero, _, _, _, _, _, _, _),
        findall(MS, (filme(_, _, Genero, _, _, _, _, _, _, MS), MS > 0), Scores),
        length(Scores, Qtd),
        Qtd >= 3,
        sum_list(Scores, Soma),
        Media is Soma / Qtd.

    ranking_generos(Ranking) :-
        setof(Media-Genero, Qtd^media_genero(Genero, Media, Qtd), ListaOrd),
        reverse(ListaOrd, Ranking).
