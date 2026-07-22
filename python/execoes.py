try:
    # Código que pode gerar uma exceção
    x = int(input("Digite um número: "))
    y = int(input("Digite outro número: "))
    resultado = x / y
    print("Resultado da divisão:", resultado)

except ValueError:
    # Trata a exceção de valor inválido (ValueError)
    print("Erro: Você deve digitar um número válido.")

except ZeroDivisionError:
    # Trata a exceção de divisão por zero (ZeroDivisionError)
    print("Erro: Divisão por zero não é permitida.")

except Exception as e:
    # Trata qualquer outra exceção genérica
    print("Ocorreu um erro:", str(e))

else:
    # Código que será executado se não houver exceções
    print("A operação foi realizada com sucesso.")

finally:
    # Código que será executado independentemente de ocorrer uma exceção ou não
    print("Fim do programa.")
