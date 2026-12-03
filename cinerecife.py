import relatorio_e_saida_MauroAguiar
import listar_filmes_e_cadastrar_filmes
import venda_e_cancelamento
import bomboniere_menu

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