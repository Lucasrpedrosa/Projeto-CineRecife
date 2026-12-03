

def menu_principal():
    print(f'{'='*20} SEJA BEM VINDO(A) AO PROGRAMA CINERECIFE {'='*20}\n\nGrupo 5 · Variante 0-1\n\nIntegrantes:\nLucas Ribeiro Pedrosa - 162581\nMauro Rogério - 257288\nPedro Cabral - 256511\nJean Soares - 256551\nJoão Arthur - 256431\n\n')
    
def promocional():
    menu_principal()
    promocional = str(input('Informe o dia da semana (exemplo: quarta-feira)>>> ')).upper()
    if promocional == 'SEGUNDA-FEIRA':
        return True
    else:
        return False
def menu_opcao():
    print(f'{'='*5} CineRecife {'='*5}\n1 - Listar filmes em cartaz\n2 - Cadastrar filme\n3 - Remover filme\n4 - Bucar filmes por gênero\n5 - Vender ingresso\n6 - Cancelar venda\n7 - Relatório da bilheteria\n8 - Bomboniere\n0 - Sair\n\n')
    opcao = int(input("Escolha uma das opções>>> "))
    if opcao < 0 or opcao > 8:
        print('@@@ Opção incorreta ou não encontrada')
    else:
        return opcao

def ler_inteiro(mensagem, minimo, maximo):
    
    while True:
        entrada = input(mensagem)
        if entrada.isdigit():
            valor = int(entrada)
            if minimo <= valor <= maximo:
                return valor
        print(f"  Digite um número inteiro entre {minimo} e {maximo}.")

def vender_bomboniere(produtos, vendas_bomboniere):
    print("\n===== BOMBONIERE =====")
    print(f"{'Código':<12} {'Produto':<25} {'Preço':>8}  {'Estoque':>8}")
    print("-" * 58)
    for codigo in produtos:
        p = produtos[codigo]
        if p["estoque"] > 0:
            print(f"{codigo:<12} {p['nome']:<25} R$ {p['preco']:>5.2f}  {p['estoque']:>6} un.")
        else:
            print(f"{codigo:<12} {p['nome']:<25} {'--- ESGOTADO ---':>18}")
    print("-" * 58)

    carrinho = []           
    codigos_no_carrinho = set()   

    while True:
        print("\nDigite o código do produto (ou ENTER para finalizar):")
        entrada = input("\nCódigo: ").lower()

        if entrada == "":
            if len(carrinho) == 0:
                print("  Carrinho vazio. Compra cancelada.")
                return
            break   

        
        if entrada not in produtos:
            print("  Código não encontrado. Tente novamente.")
            continue

        p = produtos[entrada]

        
        quantidade_no_carrinho = 0
        for item in carrinho:
            if item["codigo"] == entrada:
                quantidade_no_carrinho = item["quantidade"]
                break

        disponivel = p["estoque"] - quantidade_no_carrinho

        if disponivel <= 0:
            print(f"  Estoque insuficiente para '{p['nome']}'.")
            continue

        quantidade = ler_inteiro(
            f"  Quantidade de '{p['nome']}' (máx. {disponivel}): ",
            1,
            disponivel
        )

        
        ja_existe = False
        for item in carrinho:
            if item["codigo"] == entrada:
                item["quantidade"] += quantidade
                ja_existe = True
                break

        if not ja_existe:
            carrinho.append({
                "codigo":    entrada,
                "nome":      p["nome"],
                "preco":     p["preco"],
                "quantidade": quantidade
            })

        codigos_no_carrinho.add(entrada)
        subtotal_item = p["preco"] * quantidade
        print(f"  Adicionado: {quantidade}x {p['nome']} = R$ {subtotal_item:.2f}")

    
    total = sum(item["preco"] * item["quantidade"] for item in carrinho)

    
    tem_combo = "pipoca" in codigos_no_carrinho and "refri" in codigos_no_carrinho
    desconto_combo = 0.0

    if tem_combo:
        desconto_combo = total * 0.10
        total_final = total - desconto_combo
        print(f"\n Combo pipoca + refrigerante!\nDesconto de 10%: -R$ {desconto_combo:.2f}")
    else:
        total_final = total

   
    print(f"\n  Total da compra: R$ {total_final:.2f}")
    confirmacao = input("  Confirmar compra? (S/N): ").strip().lower()

    if confirmacao != "s":
        print("  Compra cancelada.")
        return

    
    for item in carrinho:
        produtos[item["codigo"]]["estoque"] -= item["quantidade"]

    
    id_venda = len(vendas_bomboniere) + 1

    venda = {
        "id":           id_venda,
        "itens":        carrinho,          
        "desconto":     desconto_combo,
        "total":        total_final
    }

    vendas_bomboniere.append(venda)

    print("\n---------- COMPROVANTE BOMBONIERE ----------")
    print(f"  Venda Nº {id_venda}")
    print(f"  {'Produto':<25} {'Qtd':>4}  {'Unit.':>7}  {'Subtotal':>9}")
    print("  " + "-" * 50)
    for item in carrinho:
        subtotal = item["preco"] * item["quantidade"]
        print(f"  {item['nome']:<25} {item['quantidade']:>4}x R$ {item['preco']:>5.2f}  R$ {subtotal:>7.2f}")
    print("  " + "-" * 50)
    if tem_combo:
        print(f"  Desconto combo (10%): -R$ {desconto_combo:.2f}")
    print(f"  TOTAL: R$ {total_final:.2f}")
    print("--------------------------------------------\n")


def relatorio_bomboniere(vendas_bomboniere):
    """
    Exibe o bloco da bomboniere dentro do relatório geral.
    Chame esta função ao final de gerar_relatorio().
    """

    print("\n===== RELATÓRIO — BOMBONIERE =====")

    if len(vendas_bomboniere) == 0:
        print("  Nenhuma venda na bomboniere até o momento.")
        return 0.0   

   
    total_bomboniere = sum(v["total"] for v in vendas_bomboniere)
    print(f"  Total arrecadado na bomboniere: R$ {total_bomboniere:.2f}")

   
    contagem_produtos = {}

    for venda in vendas_bomboniere:
        for item in venda["itens"]:
            codigo = item["codigo"]
            qtd = item["quantidade"]
            if codigo in contagem_produtos:
                contagem_produtos[codigo] += qtd
            else:
                contagem_produtos[codigo] = qtd

    codigo_mais_vendido = max(contagem_produtos, key=lambda c: contagem_produtos[c])
    print(f"  Produto mais vendido: {produtos[codigo_mais_vendido]['nome']} "
          f"({contagem_produtos[codigo_mais_vendido]} unidades)")

    return total_bomboniere   



