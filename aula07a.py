n1 = int(input("Primeiro valor:\n"))
n2 = int(input("Segundo valor:\n"))

s = n1 + n2
m = n1 * n2 
d = n1 / n2
r = n1 // n2
e = n1 ** n2
print(f'A soma é {s}, o produto é {m} e a divisão é {d:.3f}', end=' ')
print(f'Divisão inteira {r} e potência {e}')