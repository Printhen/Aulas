class Animal:
    def __init__(self, nome):
        self.nome = nome
    
    def mover(self):
        print(f"{self.nome} está se movendo")

class Voador:
    def voar(self):
        print(f"{self.nome} está voando")

class Aquatico:
    def nadar(self):
        print(f"{self.nome} está nadando")

class Pato(Animal, Voador, Aquatico):
    def __init__(self, nome):
        super().__init__(nome)
    
    def quack(self):
        print(f"{self.nome} está grasnando")

pato = Pato("Donald")
print("-" * 25)
pato.mover()
pato.voar()
pato.nadar()
pato.quack()
print("-" * 25)