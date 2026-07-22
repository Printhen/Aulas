def calcular_quadrado_e_cubo(numero):
    quadrado = numero ** 2
    cubo = numero ** 3
    return quadrado, cubo

resultado_quadrado, resultado_cubo = calcular_quadrado_e_cubo(int(input("Digite um número para calcular o quadrado e o cubo: ")))
print(f"O quadrado do número digitado é: {resultado_quadrado}")
print(f"O cubo do número digitado é: {resultado_cubo}")