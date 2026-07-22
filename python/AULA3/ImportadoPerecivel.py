class ProdutoPerecivel:
    def __init__(self, data_validade):
        self.data_validade = data_validade

    def verificar_validade(self, data_atual):
        if data_atual > self.data_validade:
            return f"O produto {self.nome} está vencido."
        else:
            return f"O produto {self.nome} está dentro do prazo de validade."

class ProdutoImportado:
    def __init__(self, pais_origem):
        self.pais_origem = pais_origem

    def verificar_taxa_importacao(self):
        print(f"Verificando taxa de importação do produto importado de {self.pais_origem}")

class Produto(ProdutoPerecivel, ProdutoImportado):
    def __init__(self, codigo, nome, quantidade, data_validade, pais_origem):
        self.codigo = codigo
        self.nome = nome
        self.quantidade = quantidade
        ProdutoPerecivel.__init__(self, data_validade)
        ProdutoImportado.__init__(self, pais_origem)
    
    def mostrarDetalhes(self):
        print(f"Código: {self.codigo}")
        print(f"Nome: {self.nome}")
        print(f"Quantidade: {self.quantidade}")
        print(f"Data de validade: {self.data_validade}")
        print(f"País de origem: {self.pais_origem}")
    
    def adicionarEstoque(self, quantidade):
        self.quantidade += quantidade

# Criar um objeto de um produto
produto1 = Produto(codigo = 1, nome = "Arroz", quantidade = 50, data_validade = "30/08/2026", pais_origem = "Tailândia")

# Mostrar detalhes do produto
produto1.mostrarDetalhes()

# Adicionar ao estoque ao produto
produto1.adicionarEstoque(25)

# Mostrar detalhes do produto novamente
produto1.mostrarDetalhes()

# Verificar a validade do produto
produto1.verificar_validade("22/07/2026")

# Verificar a taxa de importação
produto1.verificar_taxa_importacao()
