conjunto1 = {1, 2, 3, 4, 5}
conjunto2 = {4, 5, 6, 7, 8} 

# União
uniao = conjunto1.union(conjunto2)
print("União:", uniao)  # Mostra a união dos conjuntos

# Interseção
intersecao = conjunto1.intersection(conjunto2)
print("Interseção:", intersecao)  # Mostra a interseção dos conjuntos

# Diferença
diferenca = conjunto1.difference(conjunto2)
print("Diferença:", diferenca)  # Mostra a diferença entre os conjuntos

conjunto3 = {1, 2, 3}
conjunto4 = {3, 4, 5}

uniao2 = conjunto3 | conjunto4
print("União usando operador '|':", uniao2)  # Mostra a união

intersecao2 = conjunto3 & conjunto4
print("Interseção usando operador '&':", intersecao2)  # Mostra a interseção

diferenca2 = conjunto3 - conjunto4
print("Diferença usando operador '-':", diferenca2)  # Mostra a diferença

print(2 in conjunto1)  # Verifica se o elemento 2 está no conjunto1
conjunto1.add(6)  # Adiciona o elemento 6 ao conjunto1
print("Conjunto1 após adicionar 6:", conjunto1)  # Mostra o conjunto
conjunto1.remove(3)  # Remove o elemento 3 do conjunto1
print("Conjunto1 após remover 3:", conjunto1)  # Mostra o conjunto