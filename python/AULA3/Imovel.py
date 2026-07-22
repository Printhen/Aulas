class Imovel:
    def __init__(self, nome, uf, valor, endereco = "", area = ""):
        self.nome = nome
        self.uf = uf
        self.valor = valor
        self.endereco = endereco
        self.area = area

    def detalhar(self):
        print(f"Nome: {self.nome}")
        print(f"UF: {self.uf}")
        print(f"Valor: {self.valor}")
        print(f"Endereço: {self.endereco}")
        print(f"Área: {self.area}")
    
    def calcularImposto(self):
        if self.uf == "SP":
            return self.valor * 0.05
        elif self.uf == "RJ":
            return self.valor * 0.06
        elif self.uf == "MG":
            return self.valor * 0.04
        else:
            return self.valor * 0.03

class ImovelResidencial(Imovel):
    def __init__(self, nome, uf, valor, endereco = "", area = "", quartos = 0):
        super().__init__(nome, uf, valor, endereco, area)
        self.quartos = quartos
        self.piscina = False

    def detalhar(self):
        super().detalhar()
        print(f"Quartos: {self.quartos}")
    

class ImovelComercial(Imovel):
    ...

imovel1 = Imovel("Apartamento", "SP", 500000, "Rua A, 123", 80)
imovel1.endereco = "Rua B, 456"
imovel1.area = 90
print(imovel1.__dict__)
imovel1.detalhar()

casa = ImovelResidencial("Casa", "RJ", 800000, "Rua C, 789", 120)
casa.detalhar()

loja = ImovelComercial("Loja", "MG", 600000, "Rua D, 101", 150)
loja.detalhar()

class ImovelRural:
    def __init__(self, hectares = "", curral = "", produtiva = True):
        self.hectares = hectares
        self.curral = curral
        self.produtiva = produtiva
    
    def mesPlantacao(self, mes):
        match int(mes):
            case 1:
                print("Janeiro: Plantio de milho")
            case 2:
                print("Fevereiro: Plantio de feijão")
            case 3:
                print("Março: Plantio de soja")
            case 4:
                print("Abril: Plantio de trigo")
            case 5:
                print("Maio: Plantio de arroz")
            case 6:
                print("Junho: Plantio de cana-de-açúcar")
            case 7:
                print("Julho: Plantio de algodão")
            case 8:
                print("Agosto: Plantio de café")
            case 9:
                print("Setembro: Plantio de batata")
            case 10:
                print("Outubro: Plantio de tomate")
            case 11:
                print("Novembro: Plantio de cenoura")
            case 12:
                print("Dezembro: Plantio de cebola")

class Fazenda(Imovel, ImovelRural):
    def __init__(self, nome, uf, valor, endereco, area, hectares, curral, produtiva):
        # Envia as informações de imóvel para o Imovel
        super().__init__(nome, uf, valor, endereco, area)
        
        # Guardamos as informações rurais
        self.hectares = hectares
        self.curral = curral
        self.produtiva = produtiva

fazenda1 = Fazenda("Fazenda Boa Vista", "SP", 2000000, "Estrada Rural, km 10", 500, 100, "Curral Grande", True)
print("*********************************")
print(fazenda1.__dict__)
print("*********************************")
fazenda1.detalhar()
print("*********************************")
