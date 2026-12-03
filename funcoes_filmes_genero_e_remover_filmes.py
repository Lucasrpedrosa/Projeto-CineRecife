
def filmes_por_genero(filmes):
    print(20*"==")
    print("[BUSCAR FILMES]")
    print(20*"==")
    print("Gêneros disponíveis:")
    print("\n- Drama")
    print("- Ficção científica")
    print("- Terror")
    print("- Comédia")
    genero = input("\nDigite o gênero que deseja buscar: ")

    generos_iguais = list(filter(
        lambda filme: filme["genero"] == genero,
        filmes
    ))

    if generos_iguais:
        for filme in generos_iguais:
            print(f"\nTítulo: {filme['titulo']}")
            print(f"Gênero: {filme['genero']}")
            print(f"Classificação: {'Livre' if filme['classificacao'] == 0 else filme['classificacao']}")
            print(f"Duração: {filme['duracao']} minutos")
    else:
        print("\nNenhum filme encontrado para esse gênero.")



def remover_filme(filmes):
    print(20*"==")
    print("[REMOVER FILME]")
    print(20*"==")
    print("FILMES DISPONÍVEIS:")

    for filme in filmes:
        print(f"\nCódigo: {filme['codigo']}")
        print(f"Título: {filme['titulo']}")

    codigo = int(input("\nDigite o código do filme que deseja remover: "))

    for filme in filmes:
        if filme["codigo"] == codigo:
            filmes.remove(filme)
            print("\nFilme removido com sucesso!")
            return

    print("\nFilme não encontrado.")



