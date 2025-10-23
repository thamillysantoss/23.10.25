import random 
import time

print("Bem-vindo ao jogo de matemática!")
print("Responda o maximo que puder. Digite 'sair'para encerrar./n")

pontos = 0
rodada = 1
# Gera dois números e uma operação aleatória 

while True:
    n1 = random.radint(1,10)
    n2 = random.radint(1,10)
    operacao = random.choice(["+","-","*"])

# Calcula o resultado certo 
    if operacao == "+":
        resultado_certo + n1 + n2
    elif operacao == "-":
        resultado_certo = n1 - n2
    else:resultado_certo = n1 * n2

    print(f"Pergunta {rodada}: Quanto é {n1} {operacao} {n2}?")
    resposta = input("->")

    if resposta.lower() == "sair":
        break

# Veridica se é numero 
    if not reposta.isdigit() and not (reposta.startswith("-") and resposta[1:].isdigit()):
        print("Por favor, digite um número ou 'sair'.")
    continue

if int(resposta) == resultado_certo:
    pontos +=1 
    print("Correto!")
else:
    print(f" Errado! A resposta certa era {resultado_certo}.")

    rodada +=1
    time.sleep(1)
    print("-"*30)

    print(f"/n Fim do jogo! Você fez {pontos} pontos(s).")