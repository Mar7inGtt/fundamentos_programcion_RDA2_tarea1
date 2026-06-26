palabra= input("Ingrese una palabra")
for i in range(10):
    print(palabra)

edad = int(input("¿Cuántos años tienes? "))
for i in range(edad):
    print("Has cumplido " + str(i+1) + " años")

nr = int(input("Introduce un número entero positivo: "))
for i in range(1, nr+1, 2):
    print(i, end=", ")

nr = int(input("Introduce un número entero positivo: "))
for i in range(nr, -1, -1):
    print(i, end=", ")

monto = float(input("¿Cantidad a invertir? "))
interes = float(input("¿Interés porcentual anual? "))
anios = int(input("¿Años?"))
for i in range(years):
    monto *= 1 + interes / 100 
    print("Capital tras " + str(i+1) + " años: " + str(round(monto, 2)))

n = int(input("Introduce la altura del triángulo (entero positivo): "))
for i in range(n):
    for j in range(i+1):
        print("*", end="")
    print("")

for i in range(1, 11):
    for j in range(1, 11):
        print(i*j, end="\t")
    print("")

n = int(input("Introduce la altura del triángulo (entero positivo): "))
for i in range(1, n+1, 2):
    for j in range(i, 0, -2):
        print(j, end=" ")
    print("")
    
llave= "contraseña"
passwd =""
while passwd != llave:
    passwd = input("Introduce la contraseña: ")
print("Contraseña correcta")

nr = int(input("Introduce un número entero positivo mayor que 2: "))
i = 2
while nr % i != 0:
    i += 1
if i == nr:
    print(str(nr) + " es primo")
else:
    print(str(nr) + " no es primo")

palabra= input("Introduce una palabra: ")
for i in range(len(palabra)-1, -1, -1):
    print(palabra[i])

frase = input("Introduce una frase: ")
letra = input("Introduce una letra")
contador = 0
for i in frase:
    if i == letra:
        contador += 1
print("La letra '%s' aparece %2i veces en la frase '%s'." % (letra, contador, frase))

while True:
    frase = input("Introduce algo: ")
    if frase == "salir":
        break
    print(frase)

    