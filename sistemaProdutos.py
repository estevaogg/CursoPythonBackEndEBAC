programa = True
estoque = {}

def addProduto():
    produto = input("Digite o nome do produto: ")
    quantidade = int(input("Digite a quantidade desse produto: "))
    preco = float(input("Digite o preço dele: "))

    if produto not in estoque:
        estoque[produto] = {
            "quantidade": quantidade,
            "preco": preco
            }
                        
        print("Produto Adicionado!")
    else:
        print("O produto já existe!")

def listProdutos():
    if len(estoque) == 0:
        print("Estoque vazio.")
    else:
        for produto in sorted(estoque):
            dados = estoque[produto]
            print(f"{produto} | Quantidade: {dados['quantidade']} | Preço: R$ {dados['preco']}")

def removeProduto():
    produto_remover = input("Digite o nome do produto que deseja remover: ")

    if produto_remover in estoque:
        estoque.pop(produto_remover)
        print("Produto Removido!")
    else:
        print("Erro!! Esse produto não existe no estoque para ser removido")

def altQuantidade():
    produto_alterado = input("Digite o nome do produto que vai alterar: ")
                
    if produto_alterado in estoque:
        quantidade_nova = int(input("Digite a nova quantidade: "))
        estoque[produto_alterado]['quantidade'] = quantidade_nova
        print("Quantidade Alterada!")
    else:
        print("O produto não está no estoque")

while programa == True:
    print(estoque)
    print("1 - Adicionar Produto")
    print("2 - Listar Produtos")
    print("3 - Remover Produto")
    print("4 - Atualizar quantidade de produtos")
    print("5 - Sair do programa")
    escolha = int(input("O que você deseja fazer: "))


    match escolha:
        case 1:
            addProduto()
            
        case 2:
            listProdutos()
                    
        case 3:
            removeProduto()
        
        case 4:
            altQuantidade()
        
        case 5:
            print("Finalizado")
            break

