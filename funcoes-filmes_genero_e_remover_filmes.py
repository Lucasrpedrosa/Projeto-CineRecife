PRECO_INTEIRA = 30.00          
CAPACIDADE = 40                
CLASSIFICACOES_VALIDAS = (0, 10, 12, 14, 16, 18)   

filmes = [
    {"codigo": 101, "titulo": "Maré Alta no Capibaribe", "genero": "Drama",
     "classificacao": 12, "duracao": 110, "sessoes": ("14:00", "19:00"),
     "ocupados": {"14:00": set(), "19:00": set()}},
    {"codigo": 102, "titulo": "Robôs do Sertão", "genero": "Ficção científica",
     "classificacao": 10, "duracao": 95, "sessoes": ("15:30", "18:00", "20:30"),
     "ocupados": {"15:30": set(), "18:00": set(), "20:30": set()}},
    {"codigo": 103, "titulo": "O Segredo do Casarão", "genero": "Terror",
     "classificacao": 16, "duracao": 102, "sessoes": ("21:00",),
     "ocupados": {"21:00": set()}},
    {"codigo": 104, "titulo": "Frevo no Pé", "genero": "Comédia",
     "classificacao": 0, "duracao": 88, "sessoes": ("13:00", "16:00"),
     "ocupados": {"13:00": set(), "16:00": set()}},
]

vendas = []  

def filmes_por_genero():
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
        lambda filme: filme["genero"].lower() == genero.lower().strip(),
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



def remover_filme():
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

while True:
    remover_filme()

    continuar = input("\nDeseja remover outro filme? (s/n): ").lower()

    while continuar != "s" and continuar != "n":
        print("Opção inválida! Digite 's' ou 'n'.")
        continuar = input("Deseja continuar? (s/n): ").lower()

    if continuar == "n":
        print("Operação encerrada!")
        break

filmes_por_genero()