numeros = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

soma_total = 0

for linha in numeros:
    for numero in linha:
        print(f"Número: {numero}")
        soma_total += numero

print(f"\nA soma total de todos os números é: {soma_total}")