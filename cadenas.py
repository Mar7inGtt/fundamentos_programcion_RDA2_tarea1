nombre= input("Ingresa tu nombre")#1
numero= int(input("ingrese un numero entero"))
print((nombre + "\n")* numero)

nombre= input("Ingrese su nombre completo ")#2
nombre_minuscula= nombre.lower()
nombre_mayuscula= nombre.upper()
primera_letra= nombre.title()
print((nombre + "\n") * 3)
print((nombre.lower() + "\n") * 3)
print((nombre.upper() + "\n") * 3)
print((nombre.title() + "\n") * 3)

nombre=input("Ingrese su nombre:")#3
print(nombre.upper(), "tiene", str(len(nombre)), "letras")

nr= input("Ingrese su numero de telefono con els siguiente formato xx-xxxxxxxxx-xx")#4
print("el numero de telefono es", nr [3:-3])

frase= input("ingrese cualquier frase de sus gusto")#5
print(frase [::-1])

frase = input("Introduce una frase: ")#6
vocal = input("Introduce una vocal en minúscula:  ")
print(frase.replace(vocal, vocal.upper()))

email= input("Ingrese su email")
print(email[:email.find("@")] + "ceu.es")

pp= input("ingrese el precio del producto")
print(pp[:pp.find(".")], "euros y",  pp[pp.find(".")+1:], "centimos")

nac= input("Ingrese su fecha de nacimiento dd/mm/aaaa")
print("dia", nac[:2])
print("mes", nac[3:5])
print("año", nac[6:])

fecha = input("Introduce la fecha de tu nacimiento en formato día/mes/año: ")
dia = fecha[:fecha.find('/')]
mesaño = fecha[fecha.find('/')+1:]
mes = mesaño[:mesaño.find('/')]
año = mesaño[mesaño.find('/')+1:]
print('Día', dia)
print('Mes', mes)
print('Año', año)

cesta= ("Introduce los productos de la cesta")
print(cesta.replace(",", "\n"))

producto = input('Introduce el nombre del producto: ')
precio = float(input('Introducde el precio unitario: '))
unidades = int(input('Introduce el número de unidades: '))
print('{producto}: {unidades:3d} unidades x {precio:09.2f}€ = {total:011.2f}€'.format(producto = producto, unidades = unidades, precio = precio, total = unidades * precio))



      

