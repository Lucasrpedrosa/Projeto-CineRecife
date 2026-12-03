from relatorio_e_saida_MauroAguiar import gerar_relatorio, sair
from listar_filmes_e_cadastrar_filmes import cadastrar_filme, listar_filmes
from venda_e_cancelamento import cancelar_venda, vender_ingresso
from bomboniere_menu import ler_inteiro, vender_bomboniere, menu_opcao, menu_principal, promocional
from funcoes_filmes_genero_e_remover_filmes import remover_filme, filmes_por_genero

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

produtos = {
    "pipoca": {"nome": "Pipoca média", "preco": 18.00, "estoque": 30},
    "refri": {"nome": "Refrigerante 500 ml", "preco": 9.00, "estoque": 40},
    "agua": {"nome": "Água 500 ml", "preco": 5.00, "estoque": 25},
    "chocolate": {"nome": "Chocolate", "preco": 7.50, "estoque": 20},
}

vendas_bomboniere = []  

def main():
    promocao = promocional()
    while True:
        op = menu_opcao()
        if op == 1:
            listar_filmes(filmes, CAPACIDADE)
        elif op == 2:
            cadastrar_filme(filmes, CLASSIFICACOES_VALIDAS)
        elif op == 3:
            remover_filme(filmes)
        elif op == 4:
            filmes_por_genero(filmes)
        elif op == 5:
            vender_ingresso(filmes, vendas, promocao, CAPACIDADE, PRECO_INTEIRA)
        elif op == 6:
            cancelar_venda(filmes, vendas)
        elif op == 7:
            gerar_relatorio(filmes, vendas, CAPACIDADE)
        elif op == 8:
            vender_bomboniere(produtos, vendas_bomboniere)
        elif op == 0:
            sair(vendas)
            break
        else:
            print("Erro ao executar!!")
            break


main()
