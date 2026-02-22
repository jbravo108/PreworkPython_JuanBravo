#1. Ejercicio: Dado un número, imprime si es positivo o negativo.
num = -5
if num>0:
  print('Es positivo')
else:
  print('Es negativo')

#2. Ejercicio: Dado un número, imprime si es par o impar.
numX = 431
if numX % 2 == 0:
  print(f'El número {numX} es par')
else:
  print(f'El número {numX} es impar')
#3. Ejercicio: Dado tres números, encuentra y muestra el mayor de ellos.
num1 = 8
num2 = 112
num3 = 21
if (num1 >= num2) and (num1 >= num3):
  print('El mayor es:',num1)
elif (num2 >= num1) and (num2>=num3):
  print('El mayor es:',num2)
else:
    print('El mayor es:',num3)