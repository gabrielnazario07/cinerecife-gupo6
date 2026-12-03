# 🎬 CineRecife — Sistema de Gestão de Cinema

Projeto final da disciplina Laboratório de Programação 2026.2 — Profª Rafaella Matos

## Grupo 6

| Integrante | Matrícula | Usuário GitHub | Funções sob sua responsabilidade |
|---|---|---|---|
| Gabriel Nazário | 162538 | gabrielnazario07 | todas as funções do sistema |

- Líder: Gabriel Nazário
- Variante (pela matrícula do líder): 8-9 — R$ 26,00, sexta-feira, 35%, 36 assentos, Ficção científica

## Sobre o sistema
O CineRecife é um sistema de terminal para um cinema de bairro com uma sala. Permite listar, cadastrar, remover e buscar filmes, vender ingressos escolhendo o assento, cancelar vendas e ver o relatório da bilheteria. O programa aplica meia-entrada, desconto do dia promocional, assentos preferenciais e bloqueio por classificação indicativa.

## Como executar
1. Tenha o Python 3 instalado (ou use o Programiz).
2. Baixe o arquivo `cinerecife.py`.
3. No terminal, rode: `python cinerecife.py`

## Funcionalidades
- [x] Listar filmes
- [x] Cadastrar filme
- [x] Remover filme
- [x] Buscar por gênero
- [x] Vender ingresso
- [x] Cancelar venda
- [x] Relatório

A Bomboniere (5.9) não foi feita porque o grupo tem apenas 1 integrante.

## Estruturas de dados utilizadas
- **Lista de dictionaries (`filmes`):** guarda os filmes e seus dados.
- **Tupla (`sessoes`):** os horários não mudam depois do cadastro.
- **Dictionary de sets (`ocupados`):** cada horário guarda os assentos vendidos; o set impede repetição.
- **Lista de dictionaries (`vendas`):** cada venda é um dictionary.
- **Set (`generos`):** lista os gêneros sem repetição no relatório.
- **Dictionary de contagem:** conta os ingressos vendidos por filme.

## Como funciona cada parte

### Gabriel Nazário — funções: todas
[Escreva aqui, com suas palavras, como funcionam as principais funções e uma decisão sua. Exemplo de ponto a explicar: `calcular_preco()` aplica primeiro a meia e depois o desconto do dia.]

## Exemplo de uso
```
Código do filme: 102
Sessões:
1 - 15:30
2 - 18:00
3 - 20:30
Escolha a sessão: 1
Idade do cliente: 30
Cliente preferencial (idoso, gestante ou PcD)? (S/N): n
Número do assento: 10
Ingresso (I)nteira ou (M)eia: m

----- COMPROVANTE -----
Venda nº 1
Filme: Robôs do Sertão - código 102
Sessão: 15:30
Assento: 10
Tipo: meia
Valor: R$ 8.45
-----------------------
```

## Maior dificuldade e como resolvi
[Escreva um parágrafo seu. Se for verdade, pode ser a ordem do cálculo do preço, conferida com o exemplo adaptado: meia na sexta dá R$ 8,45.]

## Ferramentas utilizadas
GitHub (repositório), Programiz (testes do código) e Claude (IA).

## Declaração de Inteligência Artificial
- [x] Declaro que NÃO utilizei nenhuma ferramenta de IA neste projeto.
- [] Declaro que utilizei IA apenas para os fins permitidos, conforme abaixo:

| Integrante | Ferramenta | Data | Pergunta feita (copie exatamente) | O que fez com a resposta |
|---|---|---|---|---|
Declaro que todo código deste repositório foi escrito por mim.
