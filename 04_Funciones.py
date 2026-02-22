# 1. Ejercicio: Define una función que tome dos números y retorne su suma.
def sumar(a,b):
  suma = a + b
  return suma
suma = sumar(15,89)
print(f'La suma es {suma}')
# 2. Ejercicio: Define una función que tome un número y retorne su factorial.
def factorialNum(numero):
  final = 1
  factorial = 1
  while final <=numero:
    factorial = factorial * final
    final = final + 1
  return factorial
print('El factorial es:',factorialNum(7))
# 3. Ejercicio: Define una función que tome un número y determine si es primo.
def esPrimo(numero):
  contador=2
  es_primo = True
  if numero == 1 or numero == 0:
    es_primo = False
  else:
    while contador < numero:
      if (numero % contador == 0):
       es_primo = False
       break
      contador = contador+1
  return es_primo
print(esPrimo(11))
# 4. Ejercicio: Define una función que reciba una lista de números y retorne la suma de ellos
def sumaLista(lista):
  suma = 0
  for i in lista:
    suma = i + suma
  return suma
print('La suma es:', sumaLista([7,1,5,18]))
# 5. Ejercicio: Define una función que reciba una cadena de texto y retorne la cadena reversa
def reversa(cadena):
  return cadena[::-1]
print(reversa('Me gusta Python'))