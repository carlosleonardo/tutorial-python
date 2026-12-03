import math

while True:
    print("Progressão Geométrica")
    try:
        termo_inicial = int(input("Primeiro termo: "))
        razao = int(input("Razão da progressão: "))
        numero_itens = int(input("Número de itens: "))
    except ValueError:
        print("Valor invalido")
        continue

    for i in range(1, numero_itens+1):
        n = termo_inicial * math.pow(razao, i)
        print(n, end=" ")
    resposta = input("\nContinuar (S/N)? ").upper()
    if resposta == "N":
        break

