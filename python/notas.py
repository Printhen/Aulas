notas = []

for i in range(7):
    nota = float(input(f"Digite a nota {i + 1}: "))
    notas.append(nota)

soma = 0

for nota in notas:
    soma += nota

media = soma / len(notas)
print("A média das notas é:", media)