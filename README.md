# 🎬 CineRecife — Sistema de Gestão de Cinema

Projeto final da disciplina Laboratório de Programação 2026.2 — Profª Rafaella Matos

## Grupo X

| Integrante | Matrícula | Usuário GitHub | Funções sob sua responsabilidade |
|---|---|---|---|
| Pedro cabral | 256511 | predocabral7-cloud | venda e cancelamento de ingresso |

- Líder: Lucas Ribeiro Pedrosa
- Variante (pela matrícula do(a) líder): (ex.: 4-5 — R$ 28,00, quarta-feira, 30%, 45 assentos, Terror)

## Sobre o sistema
(Explique com suas palavras o que o sistema faz, em 3 a 5 linhas.)
 Essa parte do codigo foca na venda e cancelamento dos ingressos, verificando idade para classificaçao de idade pros files e para ingresso de assento prefererencial: de idoso , pcd e gestante. E se o ingresso é uma inteira ou meia alem de registrar assentos disponives.
## Como executar
1. Tenha o Python 3 instalado (ou use o Codespaces / Colab).
2. Baixe o arquivo `cinerecife.py`.
3. No terminal, rode: `python cinerecife.py`

## Funcionalidades
- [ ] Listar filmes
- [ ] Cadastrar filme
- [ ] Remover filme
- [ ] Buscar por gênero
- [x] Vender ingresso
- [x] Cancelar venda
- [ ] Relatório
(Marque com [x] o que funciona. Se algo ficou incompleto, explique aqui.)

## Estruturas de dados utilizadas
(Explique por que usou lista, tupla, set e dictionary em cada parte do sistema.)
#Listas: Armazenam o histórico de vendas com .append() na compra e .remove() no cancelamento.Utilizadas também na list comprehension para listar os assentos disponíveis e calcular o maior id
#Tuplas: Guardam os horários fixos e imutáveis das sessões em filme["sessoes"]e realizam a validação rápida de opções como ("S", "N").
#Sets: Mantêm os assentos vendidos por sessão, evitando assentos duplicados (`.add()` ao vender e `.discard()` ao cancelar)[1].
#Dicionários: Estruturam os dados do filme (com o dicionário aninhado de sessões e assentos) e organizam os registros individuais de cada venda com as 7 chaves exigidas
## Como funciona cada parte
Cada integrante escreve, com as próprias palavras, como funcionam as funções pelas quais foi responsável e uma decisão que tomou (por exemplo, por que usou um set ali). Mínimo de 1 parágrafo por integrante.
#expliquei os blocos de codigo no proprio codigo
### Nome do integrante — funções: exemplo_1(), exemplo_2()
#Pedro Cabral compra e cancelamento de ingressos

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
