PRECO_INTEIRA = 28.00          # valor da sua variante
CAPACIDADE = 45                # valor da sua variante
CLASSIFICACOES_VALIDAS = (0, 10, 12, 14, 16, 18)   # 0 = Livre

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


def buscar_por_genero():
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
