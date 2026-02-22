# 1. Ejercicio: Define una función que utilice un bucle para imprimir los primeros n números de la serie de Fibonacci.
def fibonacci(numero):
  num = 1
  if numero==0:
    fibo=0
  elif numero == 1:
    fibo=1
  else: 
    anterior=0
    actual=1
    while num < numero:
      fibo = anterior + actual
      anterior = actual
      actual = fibo
      num = num +1
  return fibo
print('Fibonacci es:', fibonacci(19))

# 2. Ejercicio: Define una función que tome un número y retorne una lista de sus divisores.
def divisores(num):
  contador = 1
  lista=[]
  while contador<=num:
    if num % contador == 0:
      lista.append(contador)
    contador = contador + 1
  return lista

print(divisores(18))

#3. Ejercicio: Define una función que tome una lista y retorne una nueva lista con los elementos únicos de la lista original
def elemeUnico(lista):
  lista2 = []
  for elem in lista:
    if elem not in lista2:
      lista2.append(elem)
  return lista2

print('Estos son los elementos únicos de la lista:', elemeUnico([4,7,8,2,8,2,4,7,12]))

#4. Ejercicio: Define una función que tome un número y retorne la suma de sus dígitos.
def sumaDigi(num):
  num = int(num)
  if num<10:
    return num
  else:
     acumulador = 0
     while num > 0:
        resto = num % 10
        acumulador = acumulador + resto
        num = num // 10
     return acumulador
print ('Suma dígitos es:',sumaDigi(908))

#5. Ejercicio: Define una función que tome una cadena y cuente el número de vocales en la cadena
def cuentaVocales(cadena):
  vocales = ['a','e','i','o','u','A','E','I','O','U']
  contador = 0
  for letra in cadena:
    if letra in vocales:
      contador = contador + 1
  return contador
print('Número de vocales:',cuentaVocales('Hola Mundo'))

#6. Ejercicio: Define una función que tome una lista y un número n, y retorne los primeros n elementos de la lista
def nPrimeros(lista,n):
  contador = 0
  lista2 = []
  while contador < n:
    lista2.append(lista[contador])
    contador = contador+1
  return lista2

print('Los "n" primeros números son:',nPrimeros([4,6,8,12,89,45,77,34],5))

#7. Ejercicio: Define una función que tome una cadena y retorne la cantidad de letras mayúsculas y minúsculas en la cadena.
def numMayMin(cadena):
  contadorMay = 0
  contadorMin = 0
  for letra in cadena:
    if letra.isupper():
      contadorMay = contadorMay + 1
    elif letra.islower():
      contadorMin = contadorMin + 1
  return contadorMay, contadorMin

may, min  = numMayMin('Hola Mundo')
print(f'Tiene {may} mayúsculas y tiene {min} minúsculas. ')


#8. Ejercicio: Define una función que tome un número y retorne True si es un número perfecto, False en caso contrario. Un número perfecto es aquel que es igual a la suma de sus divisores propios positivos. Por ejemplo, 6 es un número perfecto porque sus divisores son 1, 2 y 3, y 6 = 1 + 2 + 3.
  
def numPerfecto(num):
  sumadivisores = 0
  for i in range(1,num):
    divisor = num % i
    if divisor == 0:
      sumadivisores = sumadivisores + i
  if sumadivisores == num:
    return True
  else:
    return False

if numPerfecto(28):
  print ('Es un número perfecto')
else:
  print('No es un número perfecto')

# Ejercicio 9: Define una función que reciba un número y retorne su representación en binario.
def numBinario(num):
  if num == 0:
    return ('0')
  else:
    cadena = ''
    while num > 0:
      resto = num % 2
      cadena = cadena + str(resto)
      num = num // 2
    cadenaInv = cadena[::-1]
  return cadenaInv
print('El binario es:',numBinario(12))

# 10. Ejercicio: Define una función que reciba dos listas y retorne la intersección de ambas (los elementos que están en las dos listas).

def interseccion(lista1,lista2):
  listaInter=[]
  for i in lista1:
    if (i in lista2) and (i not in listaInter):
      listaInter.append(i)
  return listaInter

print('La lista de intersección es',interseccion([1,4,6,8,4,0,12],[0,9,12,7,8,2,6]))

# 11. Ejercicio: Define una función que tome una cadena y determine si es un palíndromo (se lee igual de izquierda a derecha que de derecha a izquierda).
def palindromo(cadena):
  cadena=cadena.lower()
  cadena2=''
  for letra in cadena:
    if letra!=' ':
      cadena2 = cadena2 + letra
  if cadena2 == cadena2[::-1]:
    return True
  else:
    return False

print(palindromo('Anita lava la tina'))

# 12. Ejercicio: Escribe un programa que imprima los números del 1 al 50, pero para múltiplos de tres imprima “Fizz” en lugar del número y para los múltiplos de cinco imprima “Buzz”. Para números que son múltiplos de tanto tres como cinco imprima “FizzBuzz”.

def multiplosCinco():
  for i in range (1,51):
    if (i % 3 == 0) and (i % 5 == 0):
      print ('FizzBuzz')
    elif i % 3 == 0:
      print ('Fizz')
    elif i % 5 == 0:
      print ('Buzz')
    else:
      print(i)

multiplosCinco()

# 13. Ejercicio: Define una función que tome una lista y retorne la lista ordenada en orden asecendente.

def listaOrden(lista):
  lista_ordenada = []
  while lista != []:
    minimo = lista[0]
    for i in lista:   
      if i <= minimo:
        minimo = i
    lista_ordenada.append(minimo)
    lista.remove(minimo)
  return lista_ordenada
print(listaOrden([23,9,1,11,7]))
# 14. Ejercicio: Define una función que reciba una lista de palabras y un entero n, y retorne la lista de palabras que son más largas que n.

def palabrasLargas (lista_palabras,num):
  nuevaLista = []
  for palabras in lista_palabras:
    if len(palabras)>num:
      nuevaLista.append(palabras)
  return nuevaLista

print('La nueva lista de palabras es:',palabrasLargas(['hola','mundo','python'],5))

# 15. Ejercicio: Define una función que tome un número y calcule su serie de Fibonacci.
def fibonacci(numero):
  num = 1
  lista_fibonacci = []
  if numero==0:
    lista_fibonacci.append(0)
  elif numero == 1:
    lista_fibonacci.append(0)
    lista_fibonacci.append(1)
  else: 
    anterior=0
    lista_fibonacci.append(anterior)
    actual=1
    lista_fibonacci.append(actual)
    while num < numero:
      fibo = anterior + actual
      anterior = actual
      actual = fibo
      lista_fibonacci.append(actual)
      num = num +1
  return lista_fibonacci
print('Fibonacci es:', fibonacci(19))

# 16. Ejercicio: Define una función que tome una lista de números y retorne el número más grande de la lista.
def masGrande(lista):
  maximo = lista[0]
  for i in lista:
    if i >= maximo:
      maximo = i
  return maximo

print('El máximo es:',masGrande([9,45,23,99,8]))

# 17. Ejercicio: Define una función que reciba un número y retorne la suma de sus dígitos al cubo.
def sumaDigitoalCubo(num):
  num = int(num)
  if num<10:
    return num ** 3
  else:
     acumulador = 0
     while num > 0:
        resto = num % 10
        resto = resto**3
        acumulador = acumulador + resto
        num = (num // 10)
     return acumulador
print ('Suma dígitos es:',sumaDigitoalCubo(31))

# 18. Ejercicio: Define una función que reciba una lista de números y retorne el segundo número más grande de la lista.
def segBig(lista):
  maximo = lista[0]
  for i in lista:
    if i >= maximo:
      maximo = i
  lista.remove(maximo)
  maximo2 = lista[0]
  for i in lista:
    if i >= maximo2:
      maximo2 = i
  return maximo2

print('El 2º máximo es:',segBig([9,45,23,99,108]))

# 19. Ejercicio: Define una función que tome dos listas y retorne True si tienen al menos un miembro en común, de lo contrario, retorne False.
def comun(lista1,lista2):
  contador = 0
  for i in lista1:
     if (i in lista2):
      contador = contador + 1
  if contador > 0:
    return True
  else:
    return False

print('Miembro en común:',comun([4,5,6,7,8],[3,0,1,9]))
# 20. Ejercicio: Define una función que tome una lista y retorne una nueva lista con los elementos de la lista original en orden inverso.
def listaInversa(lista):
  return lista[::-1]

print (listaInversa([4,8,1,9,3,6]))
# 21. Ejercicio: Define una función que reciba una cadena y cuente el número de dígitos y letras que contiene.
def contaDatos(cadena):
  contaDig = 0
  contaLet = 0
  digitos = ['0','1','2','3','4','5','6','7','8','9']
  letras = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','ñ','o','p','q','r','s','t','u','v','w','x','y','z']
  cadena = cadena.lower()
  for caracter in cadena:
    if caracter in digitos:
      contaDig = contaDig + 1
    if caracter in letras:
      contaLet = contaLet + 1
  return contaDig, contaLet

digito, letra = contaDatos('Hola tengo 45 años -> ¿y tu?')
print ('Digitos:',digito,'Letras:',letra)
#22. Ejercicio: Define una función que reciba una lista de números y retorne la suma acumulada de los números
def sumaAcumulada(listanum):
  acumulada = 0
  for i in listanum:
    acumulada = acumulada + i
  return acumulada
print('La suma acumulada es:',sumaAcumulada([1,0,3,9]))
# 23. Ejercicio: Define una función que encuentre el elemento más común en una lista.
def elemMasComun(lista):
  contadorep = 0
  repetido = 0
  for i in lista:
    contador = 0
    for j in lista:
      if i == j:
        contador= contador + 1
    if contador > contadorep:
      contadorep = contador
      repetido = i
  return repetido

print ('El más común es:',elemMasComun([5,3,1,3,8,3,2,8,8,3]))

# 24. Ejercicio: Define una función que tome un número y retorne un diccionario con la tabla de multiplicar de ese número del 1 al 10.
def tablaMulti(numero):
  tabla = {}
  for i in range(1,11):
    multiplicar = numero * i
    tabla[i] =multiplicar
  return tabla
print ('Tabla de multiplicar:',tablaMulti(8))
# 25. Ejercicio: Define una función que tome una cadena y retorne un diccionario con la cantidad de apariciones de cada caracter en la cadena.
def apariciones(cadena):
  dicci = {}
  suma = 0
  for letra in cadena:
    if letra in dicci:
      dicci[letra] = dicci[letra] + 1
    else:
      dicci[letra] = 1
  return dicci
print ('Apariciones:', apariciones('pepitoperez'))
# 26. Ejercicio: Define una función que tome dos listas y retorne la lista de elementos que no están en ambas listas.
def noEsta(lista1,lista2):
  newList = []
  for i in lista1:
    if i not in lista2:
      newList.append(i)
  for n in lista2:
    if n not in lista1:
      newList.append(n)
  return newList
print ('La nueva lista es:',noEsta([3,7,4,1],[3,4,6,9,1]))
# 27. Ejercicio: Define una función que tome una lista y retorne la lista sin duplicados.
def noDuplicate(listaI):
  newList = []
  for i in listaI:
    if i not in newList:
      newList.append(i)
  return newList
print ('Lista no duplicada es:',noDuplicate([1,2,2,3,1,4]))

# 28. Ejercicio: Define una función que reciba un número entero positivo y retorne la suma de los cuadrados de todos los números pares menores o iguales a ese número.

def funcionTelaMarinera(numeroPositivo):
  suma = 0
  n2 = 0
  listaPares = []
  for i in range(1,numeroPositivo+1):
    if i % 2 == 0:
      n2 = i**2
      listaPares.append(n2)
  for j in listaPares:
    suma = suma + j
  return suma

print('La suma de los cuadrados pares es:',funcionTelaMarinera(234))
# 29. Ejercicio: Define una función que reciba una lista de números y retorne el promedio de los números en la lista.
def media(listaNum):
  suma = 0
  for i in listaNum:
    suma = i+suma
  return suma/len(listaNum)

print('La media es:',media([4,6,1,67,4,32,65,23]))

# 30. Ejercicio: Define una función que reciba una lista de cadenas y retorne la cadena más larga en la lista.
def cadenaL(listaCadenas):
  cadenaLarga = ''
  for cadena in listaCadenas:
    if len(cadena)>len(cadenaLarga):
      cadenaLarga = cadena
  return cadenaLarga
print('La cadena más larga es:',cadenaL(['Skywalker','Solo','R2D2']))
# 31. Ejercicio: Define una función que reciba un número entero n y retorne una lista con los n primeros números primos.
def listaPrimos(n):
    listaPrimo = []
    numero = 2
    if n == 0:
        return []
    while len(listaPrimo) < n:
        es_primo = True
        for i in range(2, numero):
            if numero % i == 0:
                es_primo = False
                break
        if es_primo:
            listaPrimo.append(numero)
        numero = numero + 1
    return listaPrimo
print('La lista de los primos es:',listaPrimos(10))

#32. Ejercicio: Define una función que reciba una cadena y retorne la misma cadena pero con las palabras en orden inverso.
def inversa(cadena):
  cadenaNueva = []
  palabra = ''
  for c in cadena:
    if c != ' ':
      palabra = palabra + c
    elif c == ' ':
      cadenaNueva.append(palabra)
      palabra = ''
  cadenaNueva.append(palabra)
  cadenaNueva = cadenaNueva[::-1]
  frase = ''
  for palabra in cadenaNueva:
    frase = frase + palabra + ' '
  frase = frase[:-1]
  return frase

print('Cadena inversa:',inversa('Hola Mundo Hermoso'))

#33. Ejercicio: Escribe una función que reciba una lista de tuplas y retorne una lista ordenada basada en el último elemento de cada tupla.
def listaOrdenada(listaTuplas):
  listaorden = listaTuplas[:]
  for i in range(len(listaorden)):
    for j in range (len(listaorden)):
      if listaorden[i][1]<listaorden[j][1]:
        listaorden[i], listaorden[j] = listaorden[j], listaorden[i]
  return listaorden
print('Ordenada la lista es:',listaOrdenada([(1,3),(4,1),(2,5)]))

# 34. Ejercicio: Define una función que reciba una cadena y retorne la cantidad de letras vocales en la cadena.
def numVocal(cadena):
  cadena = cadena.lower()
  listaVocales = ['a','e','i','o','u','á','é','í','ó','ú']
  contador = 0
  for c in cadena:
    if c in listaVocales:
      contador = contador + 1
  return contador
print('El número de vocales es:',numVocal('Qué la fuerza esté contigo'))
# 35. Ejercicio: Define una función que reciba un número entero y retorne True si es un número primo, de lo contrario retorne False.

def esPrimo(numero):
  contador=2
  es_primo = True
  if numero == 0 or numero == 1:
    es_primo = False
  else:
    while contador < numero:
      if (numero % contador == 0):
       es_primo = False
       break
      contador = contador+1
  return es_primo
print(esPrimo(11))
  



    




  

  






      
    
