def gerar_relatorio(filmes, vendas, capacidade):
    print("Relatório da bilheteria")
    print("=" * 30)

    total_arrecadado = sum(venda["total"] for venda in vendas)
    total_ingressos = sum(venda["quantidade"] for venda in vendas)
    ingressos_inteira = sum(venda.get("inteiras", 0) for venda in vendas)
    ingressos_meia = sum(venda.get("meias", 0) for venda in vendas)
    contagem_por_filme = {filme["titulo"]: 0 for filme in filmes}
    generos = {filme["genero"] for filme in filmes}

    for venda in vendas:
        titulo = venda["filme"]
        contagem_por_filme[titulo] = contagem_por_filme.get(titulo, 0) + venda["quantidade"]

    print(f"Total arrecadado: R${total_arrecadado:.2f}")
    print(f"Total de ingressos vendidos: {total_ingressos}")
    print(f"Ingressos inteiros: {ingressos_inteira}")
    print(f"Ingressos meia-entrada: {ingressos_meia}")

    print("\nIngressos vendidos por filme:")
    for titulo, quantidade in contagem_por_filme.items():
        print(f"- {titulo}: {quantidade}")

    if total_ingressos:
        mais_vendido = max(contagem_por_filme, key=contagem_por_filme.get)
        print(f"Filme com mais ingressos vendidos: {mais_vendido} ({contagem_por_filme[mais_vendido]})")
    else:
        print("Ainda não há vendas para identificar o filme mais vendido.")

    print("\nTaxa de ocupação por sessão:")
    for filme in filmes:
        for sessao in filme["sessoes"]:
            ocupados = len(filme["ocupados"][sessao])
            taxa = ocupados / capacidade * 100 if capacidade else 0
            print(f"- {filme['titulo']} - {sessao}: {taxa:.1f}% ({ocupados}/{capacidade})")

    print("\nGêneros em cartaz:")
    for genero in sorted(generos):
        print(f"- {genero}")

    print("\nSimulação de reajuste de 10%:")
    for venda, novo_total in zip(vendas, map(lambda venda: venda["total"] * 1.10, vendas)):
        print(f"- {venda['filme']}: R${novo_total:.2f}")

def sair(vendas):
    print("\nResumo da bilheteria")
    print(f"Total de ingressos: {sum(venda['quantidade'] for venda in vendas)}")
    print(f"Total arrecadado: R${sum(venda['total'] for venda in vendas):.2f}")
    print("Obrigado e até logo!")
    exit()