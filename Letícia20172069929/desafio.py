# ============================================================
# DESAFIO PYTHON - ALUNO 3
# ------------------------------------------------------------
# Crie uma função chamada tabuada(numero) que:
#   1. Receba um número inteiro.
#   2. Mostre a tabuada desse número de 1 a 10 usando um laço for.
# Depois, peça o número ao usuário com input() e chame a função.
#
# Exemplo de saída (para 3):
#   3 x 1 = 3
#   3 x 2 = 6
#   ...
#   3 x 10 = 30
# ============================================================

# Escreva sua resposta abaixo:
def tabuada(numero):
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")

numero = int(input("Digite um número: "))
tabuada(numero)

Ex. de saída para o n 5:
    5 x 1 = 5
    5 x 2 = 10
    ...
    5 x 10 = 50

