qtd_pessoas = int(input("Quantas pessoas vão ficar no quarto (1 a 4)? "))

quarto = []

for i in range(qtd_pessoas):
    print(f"\n--- Cadastro do {i+1}º Hóspede ---")
    nome = input("Digite o nome: ")
    cpf = input("Digite o CPF: ")
    
    # Adiciona a sublista com nome e cpf no quarto
    quarto.append([nome, f"cpf:{cpf}"])

print("\nQuarto registrado com sucesso:")
print(quarto)