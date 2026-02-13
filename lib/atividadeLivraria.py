def sistema():
    opcoes = ["Adicionar Livro", "Listar Livros", "Remover livro", "Atualizar quantidade de livros", "Empréstimo", "Histórico", "Sair"]

    for i in range(len(opcoes)):
        print(i + 1 , " - ", opcoes[i])


historico = {}
livros = {}

def adicionar_historico(titulo, exemplares):
    if titulo in historico:
        historico[titulo]["quantidade"] += exemplares
    else:
        historico[titulo] = {
            "quantidade": exemplares
    }
    
def adicionar_livro(titulo, quantidade, nome_autor):
    livros[titulo] = {
            "quantidade": quantidade,
            "nome_autor": nome_autor
        }

def continuar_menu():
    while True:
        continuar = input("Deseja continuar? (S/N): ").lower()
        if continuar == "s":
            return True
        elif continuar == "n":
            print("Programa finalizado.")
            return False
        else:
            print("Opção inválida.")

while True:
    sistema()

    try:
        escolha = int(input("Digite sua opção: "))
    except ValueError:
        print("Digite um número válido!")
        continue

    match escolha:

        case 1:
            titulo = input("Digite o titulo do livro: ")
            quantidade = int(input("Digite a quantidade de livros: "))
            nome_autor = input("Digite o nome do autor: ")
            adicionar_livro(titulo, quantidade, nome_autor)
            print("Livro adicionado!")
            if not continuar_menu():
                break
           
        case 2:
            if not livros:
                print("Nenhum livro cadastrado.")
            else:
                for titulo, info in sorted(livros.items()):
                    print(f"Nome: {titulo} / Quantidade: {info['quantidade']} / Nome do Autor: {info['nome_autor']}")
            
            if not continuar_menu():
                break

        case 3:
            titulo = input("Digite o nome do livro que Deseja deletar: ")
            if titulo not in livros:
                print("O livro não foi encontrado")
            else:
                livros.pop(titulo)
                print("O livro foi removido com sucesso!")
            
            if not continuar_menu():
                break
        
        case 4:
            titulo = input("Digite o livro que deseja alterar a quantidade: ")
            if titulo not in livros:
                print("Livro não encontrado")
            else:
                quantidade_nova = int(input("Digite a nova quantidade: "))
                livros[titulo]["quantidade"] = quantidade_nova
            
            if not continuar_menu():
                break

        case 5:
            titulo = input("Digite o título do livro para empréstimo: ")
            if titulo not in livros:
                print("Livro não encontrado.")
            else:
                exemplares = int(input("Quantos exemplares necessita: "))
                if livros[titulo]["quantidade"] >= exemplares:
                    livros[titulo]["quantidade"] -= exemplares
                    print("Empréstimo realizado com sucesso!")
                    adicionar_historico(titulo, exemplares)
                else:
                    print(f"Você pediu {exemplares} exemplares e no sistema apenas {livros[titulo]['quantidade']} estão disponíveis")
            
            if not continuar_menu():
                break
        
        case 6:
            if not historico:
                print("Nenhum empréstimo registrado.")
            else:
                for titulo, info in historico.items():
                    print(f"Título: {titulo} / Quantidade emprestada: {info['quantidade']}")
                print()
            
            if not continuar_menu():
                break

        case 7:
            print("Programa finalizado.")
            break

        case _:
            print("Opção inválida.")
            if not continuar_menu():
                break

