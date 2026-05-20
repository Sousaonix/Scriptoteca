# funções principais do sistema (cadastro, pesquisa e atualização)

from dados import livros, prioridades, status, fila_pendente, historico_lidos
from utils import titulo


def adicionar_livro():
    # Realiza o cadastro de um livro novo com status inicial "A Ler"
    titulo("Novo Livro")

    titulo_livro = input("Digite o título: ")
    nome_autor = input("Digite o autor: ")
    ano_publicacao = input("Digite o ano de publicação: ")
    categoria = input("Digite o gênero: ")

    print("Escolha a prioridade:")
    print("1 - Baixa")
    print("2 - Média")
    print("3 - Alta")

    escolha = input("Opção: ")

    if escolha == "1":
        nivel_prioridade = prioridades[0]

    elif escolha == "2":
        nivel_prioridade = prioridades[1]

    else:
        nivel_prioridade = prioridades[2]

    novo_livro = {
        "id": len(livros) + 1,
        "nome_livro": titulo_livro,
        "autor": nome_autor,
        "ano": ano_publicacao,
        "genero": categoria,
        "prioridade": nivel_prioridade,
        "status": status[0]
    }

    livros.append(novo_livro)
    fila_pendente.append(novo_livro)

    print("Livro registrado com sucesso!")


def opcoes_consulta():
    # Exibe as opções disponíveis para pesquisa
    print("1. Buscar por título")
    print("2. Buscar por autor")
    print("3. Buscar por gênero")
    print("4. Mostrar todos")
    print()


def menu_pesquisa():
    # Menu responsável pelas consultas do sistema
    titulo("Menu de Consultas")

    opcoes_consulta()

    escolha = input("Selecione uma opção: ")

    if escolha == "1":
        buscar_titulo()

    elif escolha == "2":
        buscar_autor()

    elif escolha == "3":
        buscar_genero()

    elif escolha == "4":
        listar_livros()

    else:
        print("Escolha inválida.")


def listar_livros():
    # Mostra todos os livros cadastrados
    titulo("Lista de Livros")

    if len(livros) == 0:
        print("Ainda não existem livros cadastrados.")
        print("Cadastre um livro para continuar.")
        print()
        return

    for posicao, livro in enumerate(livros, start=1):

        print(f"LIVRO {posicao}")
        print(f"ID: {livro['id']}")
        print(f"Título: {livro['nome_livro']}")
        print(f"Autor: {livro['autor']}")
        print(f"Ano: {livro['ano']}")
        print(f"Gênero: {livro['genero']}")
        print(f"Prioridade: {livro['prioridade']}")
        print(f"Status: {livro['status']}")
        print()


def buscar_titulo():
    # Pesquisa livros pelo título
    titulo("Pesquisa por Título")

    if len(livros) == 0:
        print("Nenhum livro encontrado no sistema.")
        print()
        return

    pesquisa = input("Digite o título desejado: ").lower()

    encontrados = []

    for livro in livros:
        if pesquisa in livro["nome_livro"].lower():
            encontrados.append(livro)

    if len(encontrados) == 0:
        print("Nenhum resultado encontrado.")
        return

    for indice, livro in enumerate(encontrados, start=1):

        print(f"RESULTADO {indice}")
        print(f"ID: {livro['id']}")
        print(f"Título: {livro['nome_livro']}")
        print(f"Autor: {livro['autor']}")
        print(f"Ano: {livro['ano']}")
        print(f"Gênero: {livro['genero']}")
        print(f"Prioridade: {livro['prioridade']}")
        print(f"Status: {livro['status']}")
        print()


def buscar_autor():
    # Pesquisa livros utilizando o nome do autor
    titulo("Pesquisa por Autor")

    if len(livros) == 0:
        print("Nenhum livro cadastrado.")
        print()
        return

    pesquisa = input("Digite o nome do autor: ").lower()

    encontrados = []

    for livro in livros:
        if pesquisa in livro["autor"].lower():
            encontrados.append(livro)

    if len(encontrados) == 0:
        print("Nenhum resultado encontrado.")
        return

    for indice, livro in enumerate(encontrados, start=1):

        print(f"RESULTADO {indice}")
        print(f"ID: {livro['id']}")
        print(f"Título: {livro['nome_livro']}")
        print(f"Autor: {livro['autor']}")
        print(f"Ano: {livro['ano']}")
        print(f"Gênero: {livro['genero']}")
        print(f"Prioridade: {livro['prioridade']}")
        print(f"Status: {livro['status']}")
        print()


def buscar_genero():
    # Pesquisa livros conforme o gênero informado
    titulo("Pesquisa por Gênero")

    if len(livros) == 0:
        print("Nenhum livro disponível.")
        print()
        return

    pesquisa = input("Digite o gênero desejado: ").lower()

    encontrados = []

    for livro in livros:
        if pesquisa in livro["genero"].lower():
            encontrados.append(livro)

    if len(encontrados) == 0:
        print("Nenhum livro localizado.")
        return

    for indice, livro in enumerate(encontrados, start=1):

        print(f"RESULTADO {indice}")
        print(f"ID: {livro['id']}")
        print(f"Título: {livro['nome_livro']}")
        print(f"Autor: {livro['autor']}")
        print(f"Ano: {livro['ano']}")
        print(f"Gênero: {livro['genero']}")
        print(f"Prioridade: {livro['prioridade']}")
        print(f"Status: {livro['status']}")
        print()


def alterar_status():
    # Permite modificar o status atual do livro
    titulo("Alterar Status")

    if len(livros) == 0:
        print("Nenhum livro cadastrado.")
        print()
        return

    listar_livros()

    try:
        codigo = int(input("Informe o ID do livro: "))

    except ValueError:
        print("Digite apenas números.")
        return

    for livro in livros:

        if livro["id"] == codigo:

            print("\nSelecione o novo status:")
            print("1 - A Ler")
            print("2 - Lendo")
            print("3 - Lido")

            escolha = input("Escolha: ")

            if escolha == "1":

                livro["status"] = status[0]

                if livro not in fila_pendente:
                    fila_pendente.append(livro)

            elif escolha == "2":

                livro["status"] = status[1]

            elif escolha == "3":

                livro["status"] = status[2]

                historico_lidos.append(livro)

                if livro in fila_pendente:
                    fila_pendente.remove(livro)

            print("Status atualizado!")
            return

    print("Livro não localizado.")


def quantidade_por_status():
    # Mostra a quantidade de livros em cada categoria de status
    titulo("Resumo de Status")

    total_a_ler = 0
    total_lendo = 0
    total_lidos = 0

    for livro in livros:

        if livro["status"] == "A Ler":
            total_a_ler += 1

        elif livro["status"] == "Lendo":
            total_lendo += 1

        elif livro["status"] == "Lido":
            total_lidos += 1

    print()
    print(f"A Ler: {total_a_ler}")
    print(f"Lendo: {total_lendo}")
    print(f"Lidos: {total_lidos}")
    print()


def ver_historico():
    # Exibe os livros concluídos do mais recente para o mais antigo
    titulo("Histórico de Leitura")

    if len(historico_lidos) == 0:
        print("Nenhum livro finalizado.")
        print()
        return

    for indice, livro in enumerate(reversed(historico_lidos), start=1):

        print(f"LIVRO FINALIZADO {indice}")
        print(f"ID: {livro['id']}")
        print(f"Título: {livro['nome_livro']}")
        print(f"Autor: {livro['autor']}")
        print(f"Ano: {livro['ano']}")
        print(f"Gênero: {livro['genero']}")
        print(f"Prioridade: {livro['prioridade']}")
        print()