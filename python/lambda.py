numeros = [1, 2, 3, 4, 5, 6]

# Filtra apenas os números pares (onde o resto da divisão por 2 é zero)
pares = list(filter(lambda x: x % 2 == 0, numeros))

print(pares)  # Output: [2, 4, 6]

def dobro(x):
    return x * 2
lista = [1, 2, 3, 4, 5]
resultado = map(dobro, lista)
print(list(resultado))  # Output: [2, 4, 6, 8, 10]

lista = [1, 2, 3, 4, 5]
# Usando lambda para criar uma função anônima que calcula o dobro
resultado = map(lambda x: x * 2, lista)
print(list(resultado))  # Output: [2, 4, 6, 8, 10]

palavras = ["banana", "maçã", "laranja", "uva"]
# Usando lambda para criar uma função anônima que retorna o tamanho de cada palavra
tamanhos = list(map(lambda palavra: len(palavra), palavras))
print(tamanhos)  # Output: [6, 4, 7, 3]

palavras = ["banana", "maçã", "laranja", "uva"]
# Usando lambda para criar uma função anônima que retorna a primeira letra de cada palavra
primeiras_letras = list(map(lambda palavra: palavra[0], palavras))
print(primeiras_letras)  # Output: ['b', 'm', 'l', 'u']

palavras = ["banana", "maçã", "laranja", "uva", "abacaxi", "kiwi", "morango", "melancia", "abacate", "cereja", "pêssego", "pera", "ameixa", "framboesa", "mirtilo", "caju", "goiaba", "jabuticaba", "tangerina", "nectarina"]
# Usando lambda para criar uma função anônima que retorna as palavras que começam com a letra 'a'
palavras_com_a = list(filter(lambda palavra: palavra.startswith('a'), palavras))    
print(palavras_com_a)  # Output: ['abacaxi', 'abacate', 'ameixa']

palavras = ["banana", "maçã", "laranja", "uva", "abacaxi", "kiwi", "morango", "melancia", "abacate", "cereja", "pêssego", "pera", "ameixa", "framboesa", "mirtilo", "caju", "goiaba", "jabuticaba", "tangerina", "nectarina"]
# Usando lambda para criar uma função anônima que retorna as palavras que têm mais de 5 letras
palavras_maiores_5 = list(filter(lambda palavra: len(palavra) > 5, palavras))
print(palavras_maiores_5)  # Output: ['banana', 'laranja', 'abacaxi', 'morango', 'melancia', 'abacate', 'framboesa', 'mirtilo', 'jabuticaba', 'tangerina', 'nectarina']

frase = "Aprender Python é divertido e desafiador"
if frase.startswith("Apre"):
    print("A frase começa com 'Apre'")  # Output: A frase começa com 'Apre'
else:
    print("A frase não começa com 'Apre'")
