# Inicializa a lista de produtos vazia
produtos = []

# Verifica se existe um arquivo de produtos e o carrega
try:
    with open("produtos.txt", "r") as arquivo:
        for linha in arquivo:
            codigo, nome, quantidade = linha.strip().split(",")
            produtos.append({'codigo': codigo, 'nome': nome, 'quantidade': int(quantidade)})
except FileNotFoundError:
    # Se o arquivo não existir, apenas continua com a lista vazia
    pass

while True:
    # Exibe o menu de opções
    print("\n\nMenu de Produtos:")
    print('Incluir Produto (1)')
    print('Consultar Produto (2)')
    print('Alterar Produto (3)')
    print('Excluir Produto (4)')
    print('Listar Produtos (5)')
    print('Sair (0)')

    # Lê a opção do usuário
    opcao = input("Digite a opção desejada: ")

    if opcao == '1':
        # Inclui um novo produto na lista
        codigo = input("Digite o código do produto: ")
        nome = input("Digite o nome do produto: ")
        quantidade = int(input("Digite a quantidade do produto: "))
        produtos.append({'codigo': codigo, 'nome': nome, 'quantidade': quantidade})
        
        print("\nProduto incluído com sucesso!")
    
    elif opcao == '2':
        # Consulta um produto pelo código
        codigo = input("Digite o código do produto a ser consultado: ")
        produto_encontrado = False
        for produto in produtos:
            if produto['codigo'] == codigo:
                print(f"Código: {produto['codigo']}, Nome: {produto['nome']}, Quantidade: {produto['quantidade']}")
                produto_encontrado = True
                break
        if not produto_encontrado:
            print("\nProduto não encontrado.")
    
    elif opcao == '3':
        # Altera os dados de um produto existente
        codigo = input("Digite o código do produto a ser alterado: ")
        produto_encontrado = False
        for produto in produtos:
            if produto['codigo'] == codigo:
                novo_nome = input("Digite o novo nome do produto: ")
                nova_quantidade = int(input("Digite a nova quantidade do produto: "))
                produto['nome'] = novo_nome
                produto['quantidade'] = nova_quantidade
                print("\nProduto alterado com sucesso!")
                produto_encontrado = True
                break
        if not produto_encontrado:
            print("\nProduto não encontrado.")
    
    elif opcao == '4':
        # Exclui um produto da lista
        codigo = input("Digite o código do produto a ser excluído: ")
        produto_encontrado = False
        for i, produto in enumerate(produtos):
            if produto['codigo'] == codigo:
                del produtos[i]
                print("\nProduto excluído com sucesso!")
                produto_encontrado = True
                break
        if not produto_encontrado:
            print("\nProduto não encontrado.")
    
    elif opcao == '5':
        # Lista todos os produtos cadastrados
        if not produtos:
            print("\nNenhum produto cadastrado.")
        else:
            print("\nLista de Produtos:")
            for produto in produtos:
                print(f"Código: {produto['codigo']}, Nome: {produto['nome']}, Quantidade: {produto['quantidade']}")

    elif opcao == '0':
        # Sai do programa e salva os produtos no arquivo
        with open("produtos.txt", "w") as arquivo:
            for produto in produtos:
                arquivo.write(f"{produto['codigo']},{produto['nome']},{produto['quantidade']}\n")
        print("\nSaindo do programa. Produtos salvos com sucesso!")
        break