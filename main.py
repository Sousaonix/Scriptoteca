# arquivo principal — controle do sistema e menu de navegação

from tarefas import (
    adicionar_livro,
    menu_pesquisa,
    alterar_status,
    quantidade_por_status,
    ver_historico
)

from utils import titulo


def exibir_menu_principal():
    # Mostra as opções principais disponíveis no sistema
    titulo("Scriptoteca - Sistema de Biblioteca")

    print()
    print("1. Novo Livro")
    print("2. Pesquisar Livro")
    print("3. Alterar Status")
    print("4. Resumo por Status")
    print("5. Histórico de Leituras")
    print("6. Encerrar Programa")


while True:

    # Estrutura principal de execução do programa
    exibir_menu_principal()

    escolha_usuario = input("Digite uma opção: ")

    if escolha_usuario == "1":

        adicionar_livro()

    elif escolha_usuario == "2":

        menu_pesquisa()

    elif escolha_usuario == "3":

        alterar_status()

    elif escolha_usuario == "4":

        quantidade_por_status()

    elif escolha_usuario == "5":

        ver_historico()

    elif escolha_usuario == "6":

        print("Sistema finalizado com sucesso.")
        break

    else:

        print("Opção inválida. Escolha novamente.")