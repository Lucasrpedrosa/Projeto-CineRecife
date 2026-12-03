# 🎬 CineRecife — Sistema de Gestão de Cinema

Projeto final da disciplina Laboratório de Programação 2026.2 — Profª Rafaella Matos

## Grupo X

| Integrante | Matrícula | Usuário GitHub | Funções sob sua responsabilidade |
|---|---|---|---|
| Pedro Cabral | 256511 | predocabral7-cloud | venda e cancelamento de ingresso |
| Lucas Ribeiro | 162581 | Lucasrpedrosa | Bomboniere e organização do repositório |
| Mauro Rogério | 257288 | MauroRaff | Relatório e saida |
| Jean Soares | 256551 | JeanSoaressss | Listar e cadastrar filmes |
| João Arthur | 256431 | joaoarthurts08 | Remover e visualizar gêneros |

- Líder: Lucas Ribeiro Pedrosa
- Variante (pela matrícula do(a) líder): 0-1 - R$30,00, segunda-feira, 20%, 40 assentos, Animação

## Sobre o sistema
(Explique com suas palavras o que o sistema faz, em 3 a 5 linhas.)
É um sistema de gestão para um cinema de bairro de sala única desenvolvido para rodar no terminal.O objetivo do programa é substituir o controle manual em papel por um menu interativo que automatiza todas as rotinas da bilheteria
## Como executar
1. Tenha o Python 3 instalado (ou use o Codespaces / Colab).
2. Baixe o arquivo `cinerecife.py`.
3. No terminal, rode: `python cinerecife.py`

## Funcionalidades
- [X] Listar filmes
- [X] Cadastrar filme
- [X] Remover filme
- [X] Buscar por gênero
- [ ] Vender ingresso
- [ ] Cancelar venda
- [X] Relatório
(Marque com [x] o que funciona. Se algo ficou incompleto, explique aqui.)

#Funções: vender_ingressos() e cancelar_venda
#Funções não foram implementadas corretamente, faltante funções auxiliares como: buscar_filmes() e calcular()

## Estruturas de dados utilizadas
(Explique por que usou lista, tupla, set e dictionary em cada parte do sistema.)

#Listas: Armazenam o histórico de vendas com .append() na compra e .remove() no cancelamento. Utilizadas também na list comprehension para listar os assentos disponíveis e calcular o maior id

#Tuplas: Guardam os horários fixos e imutáveis das sessões em filme["sessoes"]e realizam a validação rápida de opções como ("S", "N").

#Sets: Mantêm os assentos vendidos por sessão, evitando assentos duplicados usando .add() ao vender e .discard() ao cancelar.

#Dicionários: Estruturam os dados do filme (com o dicionário aninhado de sessões e assentos) e organizam os registros individuais de cada venda com as 7 chaves exigidas

## Como funciona cada parte

### Responsável: Mauro Aguiar

**Funções: gerar_relatorio(filmes, vendas) e sair()**

A função `gerar_relatorio` apresenta o relatório da bilheteria, incluindo o total arrecadado, a quantidade de ingressos inteiros e meia-entrada, os ingressos vendidos por filme, o filme mais vendido, a taxa de ocupação das sessões e os gêneros em cartaz. Também realiza uma simulação de reajuste de 10% no total de cada venda.

A função `sair` exibe um resumo final com a quantidade total de ingressos vendidos e o valor arrecadado, agradece ao usuário e encerra o sistema.

### Responsável: Jean Soares

**Funções: `listar_filmes(filmes)` e `cadastrar_filme(filmes)`**

A função listar_filmes apresenta os filmes cadastrados em ordem alfabética pelo título, mostrando código, gênero, classificação indicativa, duração, horários das sessões e quantidade de assentos disponíveis.

A função cadastrar_filme permite adicionar novos filmes ao sistema, verificando se o código já existe, confirmando as informações digitadas e cadastrando os horários das sessões com os respectivos conjuntos de assentos ocupados.

### Nome do integrante — funções: exemplo_1(), exemplo_2()
#Pedro Cabral compra e cancelamento de ingressos
#João Arthur - funções: remover_filme(), filmes_por_genero()
#Lucas Ribeiro - funções: vender_bomboniere()
#Mauro Rigério - funções: 

## Exemplo de uso
(Cole aqui um trecho da saída do terminal de uma venda completa.)

## Maior dificuldade e como resolvi
a parte de calcular o id e resolvi usando max() ao inves de len() +1 pra manter a ordem mesmo se cancelar alguma venda
## Declaração de uso de Inteligência Artificial
Marque UMA opção:

- [x] Declaro que NÃO utilizei nenhuma ferramenta de IA neste projeto.
- [ ] Declaro que utilizei IA apenas para os fins permitidos, conforme abaixo:

| Integrante | Ferramenta | Data | Pergunta feita (copie exatamente) | O que fez com a resposta |
|------------|------------|------|-----------------------------------|--------------------------|
|            |            |      |                                   |                          |

Declaramos que todo o código deste repositório foi escrito pelos integrantes do grupo.
