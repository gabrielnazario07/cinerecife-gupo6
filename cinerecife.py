# CineRecife - Projeto final de Laboratório de Programação

NUMERO_GRUPO = 6
VARIANTE = "8-9"
INTEGRANTES = [("Gabriel Nazário", "162538")]

PRECO_INTEIRA = 26.00
DIA_PROMOCIONAL = "sexta"
DESCONTO_PROMO = 35
CAPACIDADE = 36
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
    {"codigo": 105, "titulo": "Estação Olinda 2099", "genero": "Ficção científica",
     "classificacao": 14, "duracao": 121, "sessoes": ("17:00", "21:30"),
     "ocupados": {"17:00": set(), "21:30": set()}},
]

vendas = []

dias_semana = ("segunda", "terça", "terca", "quarta", "quinta", "sexta", "sábado", "sabado", "domingo")


# Responsável: Gabriel Nazário
def exibir_menu():
    print()
    print("===== CINERECIFE =====")
    print("1 - Listar filmes em cartaz")
    print("2 - Cadastrar filme")
    print("3 - Remover filme")
    print("4 - Buscar filmes por gênero")
    print("5 - Vender ingresso")
    print("6 - Cancelar venda")
    print("7 - Relatório da bilheteria")
    print("8 - Bomboniere (só grupos de 4 ou 5 integrantes)")
    print("0 - Sair")


# Responsável: Gabriel Nazário
def ler_inteiro(mensagem, minimo, maximo):
    while True:
        texto = input(mensagem).strip()
        if texto.isdigit():
            numero = int(texto)
            if numero >= minimo and numero <= maximo:
                return numero
            print("Digite um número entre", minimo, "e", maximo)
        else:
            print("Digite apenas números.")


# Responsável: Gabriel Nazário
def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto != "":
            return texto
        print("Não pode ficar vazio.")


# Responsável: Gabriel Nazário
def ler_sim_nao(mensagem):
    while True:
        resposta = input(mensagem).strip().lower()
        if resposta == "s":
            return True
        elif resposta == "n":
            return False
        print("Responda com S ou N.")


# Responsável: Gabriel Nazário
def buscar_filme(filmes, codigo):
    for filme in filmes:
        if filme["codigo"] == codigo:
            return filme
    return None


# Responsável: Gabriel Nazário
def mostrar_classificacao(classificacao):
    if classificacao == 0:
        return "Livre"
    return str(classificacao) + " anos"


# Responsável: Gabriel Nazário
def mostrar_duracao(duracao):
    horas = duracao // 60
    minutos = duracao % 60
    if minutos < 10:
        return str(horas) + "h0" + str(minutos) + "min"
    return str(horas) + "h" + str(minutos) + "min"


# Responsável: Gabriel Nazário
def horario_valido(texto):
    if len(texto) != 5 or texto[2] != ":":
        return False
    if not texto[0:2].isdigit() or not texto[3:5].isdigit():
        return False
    return int(texto[0:2]) <= 23 and int(texto[3:5]) <= 59


# Responsável: Gabriel Nazário
def listar_filmes(filmes):
    if len(filmes) == 0:
        print("Nenhum filme cadastrado.")
        return
    ordenados = sorted(filmes, key=lambda f: f["titulo"].lower())
    for filme in ordenados:
        print()
        print(f"{filme['codigo']} - {filme['titulo']}")
        print("Gênero:", filme["genero"])
        print("Classificação:", mostrar_classificacao(filme["classificacao"]))
        print("Duração:", mostrar_duracao(filme["duracao"]))
        for sessao in filme["sessoes"]:
            livres = CAPACIDADE - len(filme["ocupados"][sessao])
            print(f"Sessão {sessao}: {livres} assentos livres")


# Responsável: Gabriel Nazário
def cadastrar_filme(filmes):
    while True:
        codigo = ler_inteiro("Código do filme: ", 1, 99999)
        if buscar_filme(filmes, codigo) == None:
            break
        print("Já existe um filme com esse código.")
    titulo = ler_texto("Título: ")
    genero = ler_texto("Gênero: ")
    while True:
        classificacao = ler_inteiro("Classificação (0 = Livre, 10, 12, 14, 16 ou 18): ", 0, 99)
        if classificacao in CLASSIFICACOES_VALIDAS:
            break
        print("Classificação inválida.")
    duracao = ler_inteiro("Duração em minutos (60 a 240): ", 60, 240)
    quantidade = ler_inteiro("Quantas sessões (1 a 4)? ", 1, 4)
    horarios = []
    for i in range(quantidade):
        while True:
            horario = input(f"Horário da sessão {i + 1} (HH:MM): ").strip()
            if not horario_valido(horario):
                print("Horário inválido, use o formato HH:MM.")
            elif horario in horarios:
                print("Esse horário já foi digitado.")
            else:
                break
        horarios.append(horario)
    sessoes = tuple(horarios)
    ocupados = {}
    for horario in sessoes:
        ocupados[horario] = set()
    filme = {"codigo": codigo, "titulo": titulo, "genero": genero,
             "classificacao": classificacao, "duracao": duracao,
             "sessoes": sessoes, "ocupados": ocupados}
    filmes.append(filme)
    print("Filme cadastrado!")


# Responsável: Gabriel Nazário
def remover_filme(filmes, vendas):
    codigo = ler_inteiro("Código do filme: ", 1, 99999)
    filme = buscar_filme(filmes, codigo)
    if filme == None:
        print("Filme não encontrado.")
        return
    vendas_do_filme = [v for v in vendas if v["codigo_filme"] == codigo]
    if len(vendas_do_filme) > 0:
        print("Não dá para remover, esse filme já tem vendas registradas.")
        return
    filmes.remove(filme)
    print("Filme removido.")


# Responsável: Gabriel Nazário
def filmes_por_genero(filmes, genero):
    return list(filter(lambda f: f["genero"].lower() == genero.lower(), filmes))


# Responsável: Gabriel Nazário
def buscar_por_genero(filmes):
    genero = ler_texto("Gênero: ")
    achados = filmes_por_genero(filmes, genero)
    if len(achados) == 0:
        print("Nenhum filme encontrado.")
        return
    for filme in achados:
        print(f"{filme['codigo']} - {filme['titulo']} ({filme['genero']})")


# Responsável: Gabriel Nazário
def validar_idade(idade, classificacao):
    if idade >= classificacao:
        return True
    return False


# Responsável: Gabriel Nazário
def calcular_preco(preco_base, tipo="inteira", promocional=False):
    valor = preco_base
    if tipo == "meia":
        valor = valor * 0.5
    if promocional:
        valor = valor - valor * DESCONTO_PROMO / 100
    return valor


# Responsável: Gabriel Nazário
def vender_ingresso(filmes, vendas, promocional):
    codigo = ler_inteiro("Código do filme: ", 1, 99999)
    filme = buscar_filme(filmes, codigo)
    if filme == None:
        print("Filme não encontrado.")
        return

    print("Sessões:")
    for i in range(len(filme["sessoes"])):
        print(f"{i + 1} - {filme['sessoes'][i]}")
    escolha = ler_inteiro("Escolha a sessão: ", 1, len(filme["sessoes"]))
    sessao = filme["sessoes"][escolha - 1]
    ocupados = filme["ocupados"][sessao]

    if len(ocupados) >= CAPACIDADE:
        print("Sessão lotada.")
        return

    idade = ler_inteiro("Idade do cliente: ", 0, 120)
    if not validar_idade(idade, filme["classificacao"]):
        print(f"Venda bloqueada: filme para maiores de {filme['classificacao']} anos")
        return

    preferencial = ler_sim_nao("Cliente preferencial (idoso, gestante ou PcD)? (S/N): ")

    livres = [n for n in range(1, CAPACIDADE + 1) if n not in ocupados]
    print("Assentos livres (1 a 5 são só para preferenciais):")
    for n in livres:
        print(n, end=" ")
    print()

    while True:
        assento = ler_inteiro("Número do assento: ", 1, CAPACIDADE)
        if assento in ocupados:
            print("Esse assento já está ocupado.")
            continue
        if assento <= 5 and not preferencial:
            print("Assentos de 1 a 5 são reservados para preferenciais.")
            continue
        break

    while True:
        resposta = input("Ingresso (I)nteira ou (M)eia: ").strip().lower()
        if resposta == "i":
            tipo = "inteira"
            break
        elif resposta == "m":
            tipo = "meia"
            break
        print("Digite I ou M.")

    valor = calcular_preco(preco_base=PRECO_INTEIRA, tipo=tipo, promocional=promocional)

    ocupados.add(assento)
    if len(vendas) == 0:
        novo_id = 1
    else:
        novo_id = max([v["id"] for v in vendas]) + 1
    venda = {"id": novo_id, "codigo_filme": filme["codigo"], "titulo": filme["titulo"],
             "sessao": sessao, "assento": assento, "tipo": tipo, "valor": valor}
    vendas.append(venda)

    print()
    print("----- COMPROVANTE -----")
    print("Venda nº", venda["id"])
    print("Filme:", venda["titulo"], "- código", venda["codigo_filme"])
    print("Sessão:", venda["sessao"])
    print("Assento:", venda["assento"])
    print("Tipo:", venda["tipo"])
    print(f"Valor: R$ {venda['valor']:.2f}")
    print("-----------------------")


# Responsável: Gabriel Nazário
def cancelar_venda(filmes, vendas):
    id_venda = ler_inteiro("ID da venda: ", 1, 999999)
    achada = None
    for venda in vendas:
        if venda["id"] == id_venda:
            achada = venda
    if achada == None:
        print("Venda não encontrada.")
        return
    filme = buscar_filme(filmes, achada["codigo_filme"])
    filme["ocupados"][achada["sessao"]].remove(achada["assento"])
    vendas.remove(achada)
    print(f"Venda cancelada. Valor estornado: R$ {achada['valor']:.2f}")


# Responsável: Gabriel Nazário
def gerar_relatorio(filmes, vendas):
    print()
    print("===== RELATÓRIO DA BILHETERIA =====")
    if len(vendas) == 0:
        print("Ainda não há vendas registradas.")
    else:
        total = sum([v["valor"] for v in vendas])
        inteiras = len([v for v in vendas if v["tipo"] == "inteira"])
        meias = len([v for v in vendas if v["tipo"] == "meia"])
        print(f"Total arrecadado: R$ {total:.2f}")
        print(f"Ingressos vendidos: {len(vendas)} (inteiras: {inteiras} / meias: {meias})")

        contagem = {}
        for venda in vendas:
            titulo = venda["titulo"]
            if titulo in contagem:
                contagem[titulo] += 1
            else:
                contagem[titulo] = 1
        print("Ingressos por filme:")
        for titulo in contagem:
            print(f"  {titulo}: {contagem[titulo]}")
        campeao = max(contagem, key=lambda t: contagem[t])
        print("Filme com mais ingressos:", campeao)

    print("Taxa de ocupação:")
    for filme in filmes:
        for sessao in filme["sessoes"]:
            taxa = len(filme["ocupados"][sessao]) / CAPACIDADE * 100
            print(f"  {filme['titulo']} às {sessao}: {taxa:.1f}%")

    generos = set()
    for filme in filmes:
        generos.add(filme["genero"])
    print("Gêneros em cartaz:")
    for genero in sorted(generos):
        print("  -", genero)

    if len(vendas) > 0:
        print("Simulação de reajuste de 10%:")
        reajustados = map(lambda v: v["valor"] * 1.10, vendas)
        i = 0
        for novo in reajustados:
            print(f"  Venda {vendas[i]['id']}: R$ {vendas[i]['valor']:.2f} -> R$ {novo:.2f}")
            i += 1


# Programa principal
print("=" * 45)
print(f"Grupo {NUMERO_GRUPO} · Variante {VARIANTE}")
for integrante in INTEGRANTES:
    print(f"{integrante[0]} - matrícula {integrante[1]}")
print("=" * 45)

while True:
    dia = input("Qual é o dia da semana hoje? ").strip().lower()
    if dia in dias_semana:
        break
    print("Dia inválido. Exemplo: segunda, terça, quarta...")

hoje_promocional = dia == DIA_PROMOCIONAL
if hoje_promocional:
    print(f"Hoje é dia promocional! {DESCONTO_PROMO}% de desconto nos ingressos.")

while True:
    exibir_menu()
    opcao = ler_inteiro("Opção: ", 0, 8)
    if opcao == 0:
        total = sum([v["valor"] for v in vendas])
        print(f"Ingressos vendidos: {len(vendas)} | Total arrecadado: R$ {total:.2f}")
        print("Obrigado e até a próxima!")
        break
    elif opcao == 1:
        listar_filmes(filmes)
    elif opcao == 2:
        cadastrar_filme(filmes)
    elif opcao == 3:
        remover_filme(filmes, vendas)
    elif opcao == 4:
        buscar_por_genero(filmes)
    elif opcao == 5:
        vender_ingresso(filmes, vendas, hoje_promocional)
    elif opcao == 6:
        cancelar_venda(filmes, vendas)
    elif opcao == 7:
        gerar_relatorio(filmes, vendas)
    elif opcao == 8:
        print("A bomboniere é só para grupos de 4 ou 5 integrantes.")
