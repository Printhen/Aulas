variavel_global = "Esta é uma variável global"
def imprimir_variavel():
    variavel_local = "Esta é uma variável local"
    print(variavel_local)
    print(variavel_global)
imprimir_variavel()
print(variavel_global)
print(variavel_local)  # Isso causará um erro, pois variavel_local não está definida no escopo global