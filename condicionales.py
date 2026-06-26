edad= int(input("Ingrese su edad"))
if edad < 18:
    print("Eres menor de edad")
else:
    print("Eres mayor de edad")

llave= "contraseña"
passwd= input("Introduze la contraseña")
if llave == passwd.lower():
    print("La contraseña es correcta")
else:
    print("La contraseña es incorrecta")

nr1= float(input("ingrese el primer numero"))
nr2= float(input("Ingrese el segundo numero"))
if nr2 == 0:
    print("Error")
else:
    r= nr1 / nr2 
    print(r)

nr= int(input("Ingresar un numero"))
if nr % 2 == 0:
    print("El numero", nr, "es par")
else:
    print("El numero", nr,  "es impar")

edad= int(input("Ingrese su edad"))
ingresos=float(input("Ingrese sus ingresos mensuales"))
if edad > 16 and ingresos >= 1000:
    print("Edad e ingresos validos")
else:
    print("menor de edad o ingresos bajos")

nombre= input("Ingrese su nombre")
sexo= input("Es hombre(H) o mujer(M)")
inicial= nombre[0].lower()
if (sexo.lower() == "m" and inicial < "m") or (sexo.lower() == "h" and inicial > "n"):
    grupo= "A" 
else:
    grupo= "B"
print("tu grupo es", grupo)


renta = float(input("¿Cuál es tu renta anual? "))
if renta < 10000:
    tipo = 5
elif renta < 20000:
    tipo = 15
elif renta < 35000:
    tipo = 20
elif renta < 60000:
    tipo = 30
else:
    tipo = 45
print("Tienes que pagar ", renta * tipo / 100, "€")

ganancia= 2.400
inaceptable= 0.0
aceptable=  0.4
meritorio= 0.6

puntuacion= float(input("ingrese su puntuacion"))
if puntuacion == "inaceptable":
    nivel= "inaceptable"
elif puntuacion == "aceptable":
    nivel= "acepable"
elif puntuacion == "meritatorio":
    nivel= meritatorio
else:
    nivel= ""
if nivel == "":
    print("Esta calificacion no es valida")
else:
    print("Tu nivel de rendimiento es %s" % nivel)
    print("Te corresponde cobrar %.2f€" % (puntuacion * ganancia))

edad= int(input("ingrese su edad"))
if edad < 4:
    print("la entrada es gratis")
elif edad <=18:
    print("la entrada cuesta 5 euros")
else:
    print("la entrada cuesta 10 euros ")


print("Bienvenido a la pizzeria Bella Napoli.\nTipos de pizza\n\t1- Vegetariana\n\t2- No vegetariana\n")
tipo = input("Introduce el número correspondiente al tipo de pizza que quieres:")
# Decisión sobre el tipo de pizza
if tipo == "1":
    print("Ingredientes de pizzas vegetarianas\n\t 1- Pimiento\n\t2- Tofu\n")
    ingrediente = input("Introduce el ingrediente que deseas: ")
    print("Pizza vegetariana con mozzarella, tomate y ", end="")
    if ingrediente == "1":
        print("pimiento")
    else: 
        print("tofu")
else:
    print("Ingredientes de pizzas no vegetarianas\n\t1- Peperoni\n\t2- Jamón\n\t3- Salmón\n")
    ingrediente = input("Introduce el ingrediente que deseas: ")
    print("Pizza no vegetarina con mozarrella, tomate y ", end="")
    if ingrediente == "1":
        print("peperoni")
    elif ingrediente == "2":
        print("jamón")
    else:
        print("salmón")

