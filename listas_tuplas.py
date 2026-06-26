asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
print(asignaturas)

asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
for asignatura in asignaturas:
    print("Yo estudio " + asignatura)

asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
notas = []
for asignatura in asignaturas:
    nota = input("¿Qué nota has sacado en " + asignatura + "?")
    notas.append(nota)
for i in range(len(asignaturas)):
    print("En " + asignaturas[i] + " has sacado " + notas[i])

ganador = []
for i in range(6):
    ganador.append(int(input("Introduce un número ganador: ")))
ganador.sort()
print("Los números ganadores son " + str(ganador))

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for i in range(1, 11):
    print(numeros[-i], end=", ")

asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
aprobadas = []

for asignatura in asignaturas:
    nota = float(input("¿Qué nota has sacado en " + asignatura + "?"))
    if nota >= 5:
        aprobadas.append(asignatura)
for asignatura in aprobadas:
    asignaturas.remove(asignatura)
print("Tienes que repetir " + str(asignaturas))

alfabeto = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'ñ', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
for i in range(len(alfabeto), 1, -1):
    if i % 3 == 0:
        alfabeto.pop(i-1)
print(alfabeto)


palabra = input("Introduce una palabra: ")
palabra_invertida = palabra
palabra = list(palabra)
palabra_invertida = list(palabra_invertida)
palabra_invertida.reverse()
if palabra == palabra_invertida:
    print("Es un palíndromo")
else:
    print("No es un palíndromo")

palabra = input("Introduce una palabra: ")
vocales = ['a', 'e', 'i', 'o', 'u']
for vocal in vocales:
    veces = 0
    for letra in palabra:
        if letra == vocal:
            veces += 1
    print("La vocal " + vocal + " aparece " + str(veces) + " veces")

precios = [50, 75, 46, 22, 80, 65, 8]
minimo = maximo = precios[0]
for precio in precios:
    if precio < minimo:
        minimo = precio
    elif precio > maximo:
        maximo = precio
print("El mínimo es " + str(minimo))
print("El máximo es " + str(maximo))

a = (1, 2, 3)
b = (-1, 0, 2)
producto = 0
for i in range(len(a)):
    producto += a[i] * b[i]
print("El producto de los vectores " + str(a) + " y " + str(b) + " es " + str(producto))
matriz_a = ((1, 2, 3),
            (4, 5, 6))
matriz_b = ((-1, 0),
            (0, 1),
            (1, 1))
resultado = [[0, 0],
             [0, 0]]
for fila in range(len(matriz_a)):
    for columna in range(len(matriz_b[0])):
        for k in range(len(matriz_b)):
            resultado[fila][columna] += matriz_a[fila][k] * matriz_b[k][columna]
for i in range(len(resultado)):
    resultado[i] = tuple(resultado[i])
resultado = tuple(resultado)
for i in range(len(resultado)):
    print(resultado[i])

muestra = input("Introduce una muestra de números separados por comas: ")
muestra = muestra.split(',')
n = len(muestra)
for i in range(n):
    muestra[i] = int(muestra[i])
muestra = tuple(muestra)
suma = 0
suma_cuadrados = 0
for numero in muestra:
    suma += numero
    suma_cuadrados += numero**2
media = suma / n
desviacion = (suma_cuadrados / n - media**2) ** (1/2)
print("La media es", media, ", y la desviación típica es", desviacion)

