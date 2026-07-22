def calcular_quadrado(numero):
    return numero ** 2

resultado = calcular_quadrado(int(input("Digite um número para calcular o quadrado: ")))
print(f"O quadrado do número digitado é: {resultado}")

def calcular_raiz(numero, raiz):
    if numero < 0 and raiz % 2 == 0:
        return "Erro: Raiz par de número negativo resulta em número complexo."
    return numero ** (1 / raiz)

while True:
    # Solicita os dados ao utilizador
    num_usuario = float(input("\nDigite o número base: "))
    raiz_usuario = int(input("Digite o tipo da raiz (2 para quadrada, 3 para cúbica, etc.): "))

    # Executa a função e mostra o resultado
    resultado = calcular_raiz(num_usuario, raiz_usuario)
    print(f"O resultado é: {resultado}")
    
    # Pergunta se o utilizador deseja continuar
    sair = input("\nDeseja sair? Digite 's' para sim ou pressione Enter para continuar: ")
    if sair.lower() == 's':
        print("Programa encerrado. Até à próxima!")
        break
