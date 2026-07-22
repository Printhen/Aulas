class Produto:
    def __init__(self, codigo, nome="", marca="", modelo="", valor="", quantidade=0):
        self.codigo = codigo
        self.nome = nome
        self.marca = marca
        self.modelo = modelo
        self.valor = valor
        self.quantidade = quantidade
    
    def mostrar_detahes(self):
        print("**************************************")
        print("Código: ", self.codigo)
        print("Nome: ", self.nome)
        print("Marca: ", self.marca)
        print("Modelo: ", self.modelo)
        print("Valor: ", self.valor)
        print("Quantidade em estoque: ", self.quantidade)
        print("**************************************")
    
    def vender(self, quantidade):
        if quantidade > self.quantidade:
            print("**************************************")
            print("Não é possível vender essa quantidade")
            print("Quantidade em estoque: ", self.quantidade)
            print("**************************************")
        else:
            self.quantidade -= quantidade

    def comprar(self, quantidade):
        self.quantidade += quantidade

class ProdutoEletronico(Produto):
    def __init__(self, codigo, nome="", marca="", modelo="", valor="", quantidade=0, garantia=0):
        super().__init__(codigo, nome, marca, modelo, valor, quantidade)
        self.garantia = garantia
    
    def exibeMarcaModelo(self):
        print("Marca: ", self.marca)
        print("Modelo: ", self.modelo)

    def exibeGarantia(self):
        print("Garantia: ", self.garantia)

class Notebook(ProdutoEletronico):
    def __init__(self, codigo, nome="", marca="", modelo="", valor="", quantidade=0, garantia=0, processador="", memoria="", armazenamento=""):
        super().__init__(codigo, nome, marca, modelo, valor, quantidade, garantia)
        self.processador = processador
        self.memoria = memoria
        self.armazenamento = armazenamento
    
    def exibeDetalhesNotebook(self):
        print("**************************************")
        print("Código: ", self.codigo)
        print("Nome: ", self.nome)
        print("Marca: ", self.marca)
        print("Modelo: ", self.modelo)
        print("Valor: ", self.valor)
        print("Quantidade em estoque: ", self.quantidade)
        print("Garantia: ", self.garantia)
        print("Processador: ", self.processador)
        print("Memória: ", self.memoria)
        print("Armazenamento: ", self.armazenamento)
        print("**************************************")

meu_notebook = Notebook(codigo=1, nome="Notebook", marca="Dell", modelo="Inspiron", valor=3000, quantidade=5, garantia=24, processador="Intel Core i7", memoria="16GB", armazenamento="512GB")
meu_notebook.exibeDetalhesNotebook()