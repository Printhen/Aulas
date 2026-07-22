numero = [1, 2, 3, 4]
print(len(numero))

carros = ["Fusca", "Gol", "Civic", "Corolla"]
print(carros[0])
print(len(carros))
print(carros)

carros.append("Uno")
print(carros)

carros.remove("Gol")
print(carros)

del carros[0]
print(carros)

for carro in carros:
    print(carro)

carros = sorted(carros)
print(carros)

for carro in carros:
    print(carro)