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

produto0 = Produto(codigo=1, nome="Smartphone", marca="LG", modelo="K10", valor=100, quantidade=100)
produto0.comprar(10)
produto0.vender(800)

produto1 = Produto(codigo=2, nome="Geladeira", marca="Brastemp", modelo="GT40", valor=2000, quantidade=5)

produto2 = Produto(codigo=3, nome="Notebook", marca="Dell", modelo="Inspiron", valor=3000)
produto2.comprar(5)
produto2.vender(7)

print(produto0.__dict__)
print(produto1.__dict__)
print(produto2.__dict__)

produto0.mostrar_detahes()
produto1.mostrar_detahes()
produto2.mostrar_detahes()