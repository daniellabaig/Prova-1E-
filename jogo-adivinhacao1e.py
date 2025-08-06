print ("Daniel Labaig Tavares e Pedro Felipe")
import random
num = random.randint(1, 100)
tentativas = 0
while True:
    tentativas += 1
    chute = int(input("Digite um número entre 1 e 100: "))
    if chute == num:
        print("Parabéns! Você acertou o número em", tentativas, "tentativas.")
        break
    elif chute < num:
        print("O número é maior que", chute)
    else:
        print("O número é menor que", chute)