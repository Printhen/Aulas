matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

elemento = matriz[1][2]  # Acessa o elemento na segunda linha e terceira coluna
print("Elemento na segunda linha e terceira coluna:", elemento)

for i in range(len(matriz)):
    for j in range(len(matriz[i])):
        print(f"Elemento na linha {i + 1} e coluna {j + 1}: {matriz[i][j]}")

matriz[0][1] = 10  # Modifica o elemento na primeira linha e segunda coluna
print("Matriz após a modificação:")
for row in matriz:
    print(row)