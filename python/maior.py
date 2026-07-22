def encontrar_maior_valor(lista):
    if not lista:
        return None
    maior = lista[0]
    for valor in lista:
        if valor > maior:
            maior = valor
    return maior

numeros = [3, 5, 2, 8, 10, 1]
maior_valor = encontrar_maior_valor(numeros)
print(f"O maior valor da lista é: {maior_valor}")