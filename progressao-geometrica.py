import math

print("Progressão Geométrica")
termo_inicial = int(input("Primeiro termo: "))
razao = int(input("Razão da progressão: "))
numero_itens = int(input("Número de itens: "))

for i in range(1, numero_itens+1):
    n = termo_inicial * math.pow(razao, i)
    print(n, end=" ")

