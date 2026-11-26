
# SISTEMA DE CADASTRO E BUSCA DE LIVROS
# Projeto Final - Lógica de Programação

# Lista com os livros cadastrados
livros = [
    {"codigo": 101, "titulo": "Dom Casmurro", "autor": "Machado de Assis", "ano": 1899, "disponivel": True},
    {"codigo": 102, "titulo": "O Pequeno Principe", "autor": "Antoine de Saint-Exupery", "ano": 1943, "disponivel": True},
    {"codigo": 103, "titulo": "A Culpa e das Estrelas", "autor": "John Green", "ano": 2012, "disponivel": False}
]


# Funcao para exibir o menu
def exibir_menu():
    print("\n===== SISTEMA DE BIBLIOTECA =====")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Buscar livro")
    print("4 - Remover livro")
    print("5 - Sair")


# Funcao para cadastrar um livro
def cadastrar():
    print("\n--- CADASTRAR LIVRO ---")

    try:
        codigo = int(input("Digite o codigo do livro: "))

        # Verifica se o codigo ja existe
        if buscar(codigo, mostrar=False) != -1:
            print("Esse codigo ja esta cadastrado!")
            return

        titulo = input("Digite o titulo: ").strip()
        autor = input("Digite o autor: ").strip()
        ano = int(input("Digite o ano: "))

        if not titulo or not autor or ano <= 0:
            print("Dados invalidos!")
            return

        # Cria um dicionario com os dados do livro
        novo_livro = {
            "codigo": codigo,
            "titulo": titulo,
            "autor": autor,
            "ano": ano,
            "disponivel": True
        }

        # Adiciona o livro na lista
        livros.append(novo_livro)

        print("Livro cadastrado com sucesso!")

    except ValueError:
        print("Erro: digite numeros validos nos campos numericos.")


# Funcao para listar os livros
def listar():
    print("\n--- LIVROS CADASTRADOS ---")

    if len(livros) == 0:
        print("Nenhum livro cadastrado.")
        return

    for livro in livros:
        print("-------------------------")
        print("Codigo:", livro["codigo"])
        print("Titulo:", livro["titulo"])
        print("Autor:", livro["autor"])
        print("Ano:", livro["ano"])

        if livro["disponivel"]:
            print("Disponibilidade: Sim")
        else:
            print("Disponibilidade: Nao")


# Funcao de busca sequencial
def buscar(codigo, mostrar=True):
    comparacoes = 0

    for i in range(len(livros)):
        comparacoes += 1

        if livros[i]["codigo"] == codigo:
            if mostrar:
                print("\nLivro encontrado!")
                print("Titulo:", livros[i]["titulo"])
                print("Autor:", livros[i]["autor"])
                print("Ano:", livros[i]["ano"])
                print("Comparacoes:", comparacoes)

            return i

    if mostrar:
        print("Livro nao encontrado.")
        print("Comparacoes:", comparacoes)

    return -1


# Funcao para remover um livro
def remover():
    try:
        codigo = int(input("\nDigite o codigo do livro que deseja remover: "))

        indice = buscar(codigo, mostrar=False)

        if indice != -1:
            removido = livros.pop(indice)
            print("Livro removido:", removido["titulo"])
        else:
            print("Livro nao encontrado.")

    except ValueError:
        print("Digite um codigo numerico valido.")


# Programa principal
while True:
    exibir_menu()

    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        cadastrar()

    elif opcao == "2":
        listar()

    elif opcao == "3":
        try:
            codigo = int(input("Digite o codigo do livro que deseja buscar: "))
            buscar(codigo)
        except ValueError:
            print("Digite um codigo valido.")

    elif opcao == "4":
        remover()

    elif opcao == "5":
        print("Sistema encerrado. Ate mais!")
        break

    else:
        print("Opcao invalida! Tente novamente.")
