# 🎬 CineRecife – Sistema de Gestão de Cinema

Projeto final da disciplina Laboratório de Programação 2026.2 — Profª Rafaella Matos

## Grupo X

|      Integrante      | Matrícula | Usuário GitHub |            Funções                  |
| -------------------- | --------- | -------------- | ----------------------------------- |
| Mauro Aguiar         | 257288    | MauroRaff      | Relatório da bilheteria e saída     |

## Sobre o sistema

O CineRecife é um sistema de gerenciamento de cinema que permite cadastrar e listar filmes, organizar sessões, controlar vendas de ingressos e consultar informações da bilheteria.

## Variante

- Final da matrícula do líder: 1
- Preço da inteira: R$ 30,00
- Dia promocional: Segunda-feira
- Desconto: 20%
- Capacidade da sala: 40 assentos
- Gênero do filme extra: Não informado

## Funcionalidades

- [ ] Listar filmes
- [ ] Cadastrar filmes
- [ ] Remover filme
- [ ] Buscar filmes por gênero
- [ ] Vender ingresso
- [ ] Cancelar venda
- [x] Relatório da bilheteria

## Como funciona cada parte

### Responsável: Mauro Aguiar

**Funções: gerar_relatorio(filmes, vendas) e sair()**

A função `gerar_relatorio` apresenta o relatório da bilheteria, incluindo o total arrecadado, a quantidade de ingressos inteiros e meia-entrada, os ingressos vendidos por filme, o filme mais vendido, a taxa de ocupação das sessões e os gêneros em cartaz. Também realiza uma simulação de reajuste de 10% no total de cada venda.

A função `sair` exibe um resumo final com a quantidade total de ingressos vendidos e o valor arrecadado, agradece ao usuário e encerra o sistema.

## Como executar

1. Tenha o Python 3 instalado.
2. Baixe os arquivos do projeto.
3. Abra o terminal na pasta do projeto.
4. Execute o arquivo principal do sistema: `python cinerecife.py`

## Estruturas de dados utilizadas

- Listas
- Tuplas
- Conjuntos
- Dicionários

## Maior dificuldade e como resolvi

Minha maior dificuldade foi utilizar corretamente o parâmetro `key` para identificar o filme com a maior quantidade de ingressos vendidos no relatório. Pesquisei como a função deveria ser usada e apliquei o parâmetro em testes até compreender seu funcionamento e obter o resultado esperado.

## Declaração de uso de Inteligência Artificial

Marque UMA opção:

- [ ] Declaro que NÃO utilizei nenhuma ferramenta de IA neste projeto.
- [x] Declaro que utilizei IA apenas para os fins permitidos, conforme abaixo:

Diário:
02/12 - Mauro Aguiar
- O que fiz: montei o relatório da bilheteria usando o sorted e map com lambda, além da função sair, fazendo um resumo rápido.
- Erro ou dificuldade: Tive dificuldade com o uso do key.
- Como resolvi: Pesquisei como usa-lo de maneira correta e apliquei no código testando.
- Próximo passo: Fazer a Bomboniere