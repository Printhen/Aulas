conjunto = set([4, 5, 6, 7, 8, 9])
print("Conjunto:", conjunto)  # Mostra o conjunto completo

# tupla
tupla = (1, 2, 3, 4, 5)
print("Tupla:", tupla)  # Mostra a tupla completa

pessoa = {
    "nome": "João",
    "telefone": "123456789",
    "idade": 30,
    "cidade": "São Paulo"
}
print("Pessoa:", pessoa)  # Mostra o dicionário completo

pessoas = [
    {
        "nome": "João",
        "telefone": "123456789",
        "idade": 30,
        "cidade": "São Paulo"
    },
    {
        "nome": "Maria",
        "telefone": "987654321",
        "idade": 25,
        "cidade": "Rio de Janeiro"
    },
    {
        "nome": "Pedro",
        "telefone": "456789123",
        "idade": 35,
        "cidade": "Belo Horizonte"
    },
    {
        "nome": "Ana",
        "telefone": "321654987",
        "idade": 28,
        "cidade": "Curitiba"
    }
]

print("Pessoas:", pessoas)  # Mostra a lista de dicionários completa
print("Nome da primeira pessoa:", pessoas[0]["nome"])  # Acessa o nome da primeira pessoa
print("Telefone da segunda pessoa:", pessoas[1]["telefone"])  # Acessa o telefone da segunda pessoa
print("Idade da terceira pessoa:", pessoas[2]["idade"])  # Acessa a idade da terceira pessoa
print("Cidade da quarta pessoa:", pessoas[3]["cidade"])  # Acessa a cidade da quarta pessoa