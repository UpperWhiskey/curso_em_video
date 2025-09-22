from decimal import Decimal

sal = Decimal(input("Salário: "))

print(f'Novo salario: {sal+(sal*15/100)}')