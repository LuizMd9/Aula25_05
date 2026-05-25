import random 

numero_secreto = random.randint(1,100)
tentativas = 0
acertou = False

print("Tende adivinhar o número entre 1 e 100!")

while not acertou:
    palpite = int(input("Digite o seu palpite:  "))
    tentativas += 1
    
    if palpite == numero_secreto:
        print(f"Parabéns! Você acertou em {tentativas} tentativas.")
        acertou = True
    elif palpite < numero_secreto:
        print("O número secreto é maior")
    else:
        print("O número secreto é menor")
    