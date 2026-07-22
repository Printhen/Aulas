# Mensagem de introdução (roda apenas uma vez ao abrir o programa)
print("Olá! Eu sou o seu assistente matemático.")
print("Eu posso te ajudar a fazer contas de soma, subtração, multiplicação e divisão.")
print("Você pode falar naturalmente comigo (ex: 'quero somar' ou 'quanto é menos').")
print("Para encerrar o programa, basta digitar 'sair'.\n")

# Definição dos grupos de sinônimos (palavras-chave)
sinonimos_soma = ["soma", "somar", "mais", "adição", "adicao", "juntar", "acrescentar", "total"]
sinonimos_sub = ["subtração", "subtracao", "subtrair", "menos", "diminuir", "diferença", "resto"]
sinonimos_mult = ["multiplicação", "multiplicacao", "multiplicar", "vezes", "dobro", "triplo", "produto"]
sinonimos_div  = ["divisão", "divisao", "dividir", "metade", "parcelar", "quociente"]
sinonimos_sair = ["sair", "parar", "fechar", "encerrar", "tchau", "fim"]

def verificar_intencao(frase, lista_sinonimos):
    return any(palavra in frase for palavra in lista_sinonimos)

# O LOOP PRINCIPAL COMEÇA AQUI
while True:
    print("-" * 40) # Linha divisória para organizar visualmente o terminal
    frase_usuario = input("\nO que você deseja fazer agora? ").lower()

    # 1. Verifica se o usuário quer sair do programa
    if verificar_intencao(frase_usuario, sinonimos_sair):
        print("\nObrigado por usar o assistente matemático. Até mais!")
        break # Quebra o loop e encerra o programa

    # 2. Verifica as intenções de cálculo
    elif verificar_intencao(frase_usuario, sinonimos_soma):
        print("→ Entendi! Você quer fazer uma adição.")
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        print(f"Resultado: {num1} + {num2} = {num1 + num2}")

    elif verificar_intencao(frase_usuario, sinonimos_sub):
        print("→ Entendi! Você quer fazer uma subtração.")
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        print(f"Resultado: {num1} - {num2} = {num1 - num2}")

    elif verificar_intencao(frase_usuario, sinonimos_mult):
        print("→ Entendi! Você quer fazer uma multiplicação.")
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        print(f"Resultado: {num1} × {num2} = {num1 * num2}")

    elif verificar_intencao(frase_usuario, sinonimos_div):
        print("→ Entendi! Você quer fazer uma divisão.")
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        if num2 == 0:
            print("Erro: Não é possível dividir por zero!")
        else:
            print(f"Resultado: {num1} ÷ {num2} = {num1 / num2}")

    # 3. Caso o usuário digite algo que o programa não entende
    else:
        print("\n[!] Não consegui entender a operação.")
        print("Lembre-se: eu faço contas de soma, subtração, multiplicação e divisão.")
        print("Se quiser encerrar, digite 'sair'.")