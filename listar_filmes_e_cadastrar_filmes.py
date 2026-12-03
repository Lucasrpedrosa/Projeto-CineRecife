
# Responsável pelas funções Listar filmes e Cadastrar filmes: Jean Soares Santos

# Função 1 - Listar filmes em cartaz

def listar_filmes(filmes, capacidade):
    if len(filmes) == 0:
        print("\nNão existem filmes cadastrados.")
    else:
        # organiza os filmes em ordem alfabética
        filmes_ordenados = sorted(filmes, key=lambda filme: filme["titulo"])

        print("\nFILMES EM CARTAZ:")

        for filme in filmes_ordenados:
            # formata a classificação indicativa
            if filme["classificacao"] == 0:
                classificacao = "Livre"
            else:
                classificacao = str(filme["classificacao"]) + " anos"

            # converte a duração de minutos para horas e minutos
            horas = filme["duracao"] // 60
            minutos = filme["duracao"] % 60

            print("\nCódigo:", filme["codigo"])
            print("Título:", filme["titulo"])
            print("Gênero:", filme["genero"])
            print("Classificação:", classificacao)
            print(f"Duração: {horas:02d}:{minutos:02d}")

            print("Sessões:")

            for horario in filme["sessoes"]:
                # calcula os assentos disponíveis
                assentos_vendidos = len(filme["ocupados"][horario])
                assentos_livres = capacidade - assentos_vendidos

                print("  Horário:", horario,
                      "| Assentos livres:", assentos_livres)


# Função 2 - Cadastrar filme

def cadastrar_filme(filmes, classificacoes_validas):
    print("\nCADASTRAR FILME:")

    # solicita um código inteiro que ainda não exista
    while True:
        texto = input("Digite o código do filme: ").strip()

        if texto.isdigit():
            codigo = int(texto)

            codigo_existe = False

            for filme in filmes:
                if filme["codigo"] == codigo:
                    codigo_existe = True

            if codigo_existe:
                print("Esse código já está cadastrado. Tente outro.")
            else:
                break
        else:
            print("Digite um código inteiro válido.")

    # solicita o título
    while True:
        titulo = input("Digite o título do filme: ").strip()

        if titulo != "":
            break
        else:
            print("O título não pode ficar vazio.")

    # solicita o gênero
    while True:
        genero = input("Digite o gênero do filme: ").strip()

        if genero != "":
            break
        else:
            print("O gênero não pode ficar vazio.")

    # solicita uma classificação indicativa válida
    while True:
        texto = input("Classificação (0, 10, 12, 14, 16 ou 18): ").strip()

        if texto.isdigit():
            classificacao = int(texto)

            if classificacao in classificacoes_validas:
                break
            else:
                print("Classificação inválida.")
        else:
            print("Digite uma classificação numérica.")

    # solicita a duração entre 60 e 240 minutos
    while True:
        texto = input("Digite a duração do filme em minutos: ").strip()

        if texto.isdigit():
            duracao = int(texto)

            if duracao >= 60 and duracao <= 240:
                break
            else:
                print("A duração deve estar entre 60 e 240 minutos.")
        else:
            print("Digite uma duração válida.")

    # pergunta a quantidade de sessões
    while True:
        texto = input("Quantas sessões o filme terá (1 a 4)? ").strip()

        if texto.isdigit():
            quantidade_sessoes = int(texto)

            if quantidade_sessoes >= 1 and quantidade_sessoes <= 4:
                break
            else:
                print("Escolha uma quantidade entre 1 e 4.")
        else:
            print("Digite um número inteiro.")

    # lê os horários e guarda em uma lista temporária
    sessoes_lista = []

    for i in range(quantidade_sessoes):
        horario = input("Digite o horário da sessão: ").strip()
        sessoes_lista.append(horario)

    # converte a lista de horários em uma tupla
    sessoes = tuple(sessoes_lista)

    # cria um dicionário com conjuntos vazios para cada horário
    ocupados = {}

    for horario in sessoes:
        ocupados[horario] = set()

    # cria o dicionário do novo filme
    novo_filme = {
        "codigo": codigo,
        "titulo": titulo,
        "genero": genero,
        "classificacao": classificacao,
        "duracao": duracao,
        "sessoes": sessoes,
        "ocupados": ocupados
    }

    # adiciona o filme à lista
    filmes.append(novo_filme)

    print("\nFilme cadastrado com sucesso!")
    print("Título:", titulo)
    print("Código:", codigo)
