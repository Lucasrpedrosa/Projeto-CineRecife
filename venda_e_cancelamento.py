def ler_inteiro(mensagem, minimo, maximo):
    
    while True:
        entrada = input(mensagem)
        if entrada.isdigit():
            valor = int(entrada)
            if minimo <= valor <= maximo:
                return valor
        print(f"  Digite um número inteiro entre {minimo} e {maximo}.")



def vender_ingresso(filmes, vendas, promocional, capacidade, assentos_preferenciais):
    
    
    codigo_filme = ler_inteiro("Digite o código do filme: ", 1, 999999)
    filme = buscar_filme(filmes, codigo_filme)

    if filme is None:
        print("Filme não encontrado.")
        return

# mostra as sessões do filme (o usuário conta a partir do 1)

    print(f"Sessões de {filme['titulo']}:")
    for indice in range(len(filme["sessoes"])):
        print(f"{indice + 1}. {filme['sessoes'][indice]}")

# escolha da sessão

    escolha_sessao = ler_inteiro(
        "Escolha o número da sessão: ", 1, len(filme["sessoes"])
    )
    sessao = filme["sessoes"][escolha_sessao - 1]
    assentos_ocupados = filme["ocupados"][sessao]

# se todos os assentos já estão ocupados, não dá para vender

    if len(assentos_ocupados) >= CAPACIDADE:
        print("Essa sessão está lotada.")
        return

# confere se a idade do cliente permite assistir ao filme

    idade = ler_inteiro("Digite a idade do cliente: ", 0, 120)
    if not validar_idade(idade, filme["classificacao"]):
        print(
            f"Venda bloqueada: filme para maiores de "
            f"{filme['classificacao']} anos."
        )
        return

# pergunta se o cliente é preferencial (repete até digitar S ou N)

    while True:
        preferencial = input(
            "Cliente preferencial (idoso, gestante ou PcD)? (S/N): "
        ).strip().upper()
        if preferencial in ("S", "N"):
            break
        print("Digite S ou N.")

# monta a lista de assentos livres para esse tipo de cliente:
# cliente comum não pode usar os assentos reservados

    assentos_livres = [
        numero
        for numero in range(1, capacidade + 1)
        if numero not in assentos_ocupados
        and (preferencial == "S" or numero > assentos_preferenciais)
    ]

# se não sobrou nenhum, sai da função (evita o loop infinito)
    if len(assentos_livres) == 0:
        print("Não há assentos disponíveis para este tipo de cliente.")
        return

    print(f"Assentos livres: {assentos_livres}")

# escolha do assento (repete até digitar um assento válido)

    while True:
        assento = ler_inteiro(
            f"Escolha um assento de 1 a {capacidade}: ", 1, capacidade
        )

        if assento in assentos_ocupados:
            print("Esse assento já está ocupado.")
        elif assento <= assentos_preferenciais and preferencial == "N":
            print("Esse assento é reservado para clientes preferenciais.")
        else:
            break

# pergunta o tipo do ingresso (repete até digitar I ou M)

    while True:
        tipo_codigo = input(
            "Tipo do ingresso: (I)nteira ou (M)eia: "
        ).strip().upper()
        if tipo_codigo in ("I", "M"):
            break
        print("Digite I para inteira ou M para meia.")

    if tipo_codigo == "I":
        tipo = "Inteira"
    else:
        tipo = "Meia"

# calcula o valor do ingresso

    valor = calcular_preco(
        preco_base=preco_inteira,
        tipo=tipo.lower(),
        promocional = promocional    )

# gera o id da venda: 1 se for a primeira, senão o maior id + 1

    if len(vendas) == 0:
        id_venda = 1
    else:
        id_venda = max(venda["id"] for venda in vendas) + 1

# marca o assento como ocupado e registra a venda na lista

    assentos_ocupados.add(assento)
    venda = {
        "id": id_venda,
        "codigo_filme": codigo_filme,
        "titulo": filme["titulo"],
        "sessao": sessao,
        "assento": assento,
        "tipo": tipo,
        "valor": valor,
    }
    vendas.append(venda)

#imprime o comprovante da venda

    print("\n--- Comprovante da venda ---")
    print(f"ID da venda: {venda['id']}")
    print(f"Código do filme: {venda['codigo_filme']}")
    print(f"Filme: {venda['titulo']}")
    print(f"Sessão: {venda['sessao']}")
    print(f"Assento: {venda['assento']}")
    print(f"Tipo: {venda['tipo']}")
    print(f"Valor: R$ {venda['valor']:.2f}")

#Cancelamento de vendas

def cancelar_venda(filmes, vendas):
    # sem vendas não há o que cancelar
    if len(vendas) == 0:
        print("Não há vendas para cancelar.")
        return

    id_venda = ler_inteiro("Digite o ID da venda para cancelar: ", 1, 999999)

    # procura a venda pelo id (fica None se não achar)
    venda_encontrada = None
    for venda in vendas:
        if venda["id"] == id_venda:
            venda_encontrada = venda
            break

    if venda_encontrada is None:
        print("Venda não encontrada.")
        return

    # libera o assento da sessão correspondente
    filme = buscar_filme(filmes, venda_encontrada["codigo_filme"])
    if filme is not None:
        filme["ocupados"][venda_encontrada["sessao"]].discard(
            venda_encontrada["assento"]
        )

    # tira a venda da lista (depois do laço, nunca durante)
    vendas.remove(venda_encontrada)

    print(f"Venda {id_venda} cancelada.")
    print(f"Valor estornado: R$ {venda_encontrada['valor']:.2f}")
