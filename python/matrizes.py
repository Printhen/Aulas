numeros = [
    [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ],
    [
        [10, 11, 12],
        [13, 14, 15],
        [16, 17, 18]
    ],
    [
        [19, 20, 21],
        [22, 23, 24],
        [25, 26, 27]
    ]
]

print(numeros[0][0][0])  # Acessa o primeiro elemento do primeiro grupo
print(numeros[1][1][1])  # Acessa o elemento central do segundo grupo
print(numeros[2][2][2])  # Acessa o elemento central do terceiro grupo
print(len(numeros))  # Mostra quantos grupos existem na lista principal
print(len(numeros[0]))  # Mostra quantos elementos existem no primeiro grupo
print(len(numeros[0][0]))  # Mostra quantos elementos existem na primeira sub-lista do primeiro grupo
print(len(numeros[1][1]))  # Mostra quantos elementos existem na segunda sub-lista do segundo grupo
print(len(numeros[2][2]))  # Mostra quantos elementos existem na terceira sub-lista do terceiro grupo
print(numeros[0][0])  # Mostra a primeira sub-lista do primeiro grupo
print(numeros[1][1])  # Mostra a segunda sub-lista do segundo grupo
print(numeros[2][2])  # Mostra a terceira sub-lista do terceiro grupo