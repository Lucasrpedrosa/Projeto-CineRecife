# 🎬 CineRecife – Sistema de Gestão de Cinema

Projeto final da disciplina Laboratório de Programação  2026.2 — Profª Rafaella Matos


## Grupo X

|      Integrante      |   Matrícula   |  Usuário GitHub  |            Funções               |
| -------------------- | ------------- | ---------------- | -------------------------------- |
|  Jean Soares Santos  |    256551     |  JeanSoaressss   | Listar filmes e Cadastrar filmes |

## Sobre o sistema

O CineRecife é um sistema de gerenciamento de cinema que permite cadastrar e listar filmes, organizar sessões, controlar vendas de ingressos e consultar informações da bilheteria.

## Variante

- Final da matrícula do líder: 1
- Preço da inteira: R$ 30,00
- Dia promocional: Segunda-feira
- Desconto: 20%
- Capacidade da sala: 40 assentos
- Gênero do filme extra: 

## Funcionalidades

- [x] Listar filmes
- [x] Cadastrar filmes
- [ ] Remover filme
- [ ] Buscar filmes por gênero
- [ ] Vender ingresso
- [ ] Cancelar venda
- [ ] Relatório da bilheteria

## Como funciona cada parte

### Responsável: Jean Soares

**Funções: `listar_filmes(filmes)` e `cadastrar_filme(filmes)`**

A função listar_filmes apresenta os filmes cadastrados em ordem alfabética pelo título, mostrando código, gênero, classificação indicativa, duração, horários das sessões e quantidade de assentos disponíveis.

A função cadastrar_filme permite adicionar novos filmes ao sistema, verificando se o código já existe, confirmando as informações digitadas e cadastrando os horários das sessões com os respectivos conjuntos de assentos ocupados.

## Como executar

1. Tenha o Python 3 instalado.
2. Baixe o arquivo cinerecife.py.
3. Abra o terminal na pasta do projeto.
4. Execute: `python cinerecife.py`

## Estruturas de dados utilizadas

- Listas
- Tuplas
- Conjuntos
- Dicionários

## Maior dificuldade e como resolvi (Escreva um parágrafo.)

Minha maior dificuldade foi como eu poderia mostrar os assentos ocupados. Assim, criei um dicionário de conjunto vazio chamado "ocupados", para poder facilitar o acesso dos assentos ocupados em cada horário.

## Declaração de uso de Inteligência Artificial

Marque UMA opção:
- [] Declaro que NÃO utilizei nenhuma ferramenta de IA neste projeto.
- [x] Declaro que utilizei IA apenas para os fins permitidos, conforme
abaixo:

# Diário de desenvolvimento — CineRecife

## Jean Soares
- O que fiz: montagem das funções Listar filmes em cartaz e Cadastrar filmes.
- Erro ou dificuldade: montagem do conjunto vazio "ocupados".
- Como resolvi: criação de um dicionário "ocupados" com conjunto vazio.
- Próximo passo: fazer Buscar filmes e Vender ingressos.