# Atividade 1
numero = int(input("Digite um número: "))
dobro = numero * 2
print("O dobro de", numero, "é", dobro)

# Atividade 2
idade = int(input("Digite a sua idade: "))

if idade >= 18:
    print("Maior de idade")
else:
    print("Menor de idade")

# Atividade 3
nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))

media = (nota1 + nota2) / 2

print("Média:", media)

# Atividade 4
for i in range(1, 10):
    print(i)

# Atividade 5
numero1 = float(input("Número 1: "))
numero2 = float(input("Número 2: "))

print("Soma:", numero1 + numero2)
print("Subtração:", numero - numero2)
print("Multiplicação:", numero1 * numero2)
print("Divisão:", numero1 / numero2)