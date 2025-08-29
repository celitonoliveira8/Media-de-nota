welcome = input('Vamos calcular a média dos seu aluno! Aperte enter para continuar.')
while True:
    try:
        n1 = float(input('Nota 1: '))
        break
    except ValueError:
        print('Insira apenas números!')

while True:
    try:
        n2 = float(input('Nota 2: '))
        break
    except ValueError:
        print('Insira apnenas números! Ainda não entendeu?')
n3 = (n1 + n2) / 2
print(f'A média é de {n3:.2f}')