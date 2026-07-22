def fatorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fatorial(n - 1)

print(fatorial(5))  # Saída: 120
print(fatorial(0))  # Saída: 1
print(fatorial(1))  # Saída: 1
print(fatorial(6))  # Saída: 720

resultado = fatorial(int(input("Digite um número para calcular o fatorial: ")))
print(f"O fatorial do número é: {resultado}")