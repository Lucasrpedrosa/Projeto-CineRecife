def menu_principal():
    print(f'{'='*20} SEJA BEM VINDO(A) AO PROGRAMA CINERECIFE {'='*20}\n\nGrupo 5 · Variante 0-1\n\nIntegrantes:\nLucas Ribeiro Pedrosa - 162581\nMauro Rogério - 257288\nPedro Cabral - 256511\nJean Soares - 256551\nJoão Arthur - 256431\n\n')
    print(f'{'='*5} CineRecife {'='*5}\n1 - Listar filmes em cartaz\n2 - Cadastrar filme\n3 - Remover filme\n4 - Bucar filmes por gênero\n5 - Vender ingresso\n6 - Cancelar venda\n7 - Relatório da bilheteria\n8 - Bomboniere\n0 - Sair\n\n')

def menu_opcao():
    menu_principal()
    opcao = int(input("Escolha uma das opções>>> "))
    if opcao < 0 or opcao > 8:
        print('@@@ Opção incorreta ou não encontrada')
    else:
        return opcao