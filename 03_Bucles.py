#1. Ejercicio: Imprime los números del 1 al 10 usando un bucle for.
for i in range(10):
  print(i+1)

#2. Ejercicio: Imprime los números pares del 1 al 20 usando un bucle while.
numero = 1
while numero<=20:
  if numero % 2 == 0:
    print(numero)
  numero = numero + 1
#3. Ejercicio: Usa un bucle para calcular la suma de los números del 1 al 100.
suma = 0
for i in range(101):
  suma = suma + i
print(suma)