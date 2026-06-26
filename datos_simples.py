print("Hola mundo!!") #1

bienvenido= "Hola mundo" #2
print(bienvenido)

nombre = input("Ingresa tu nombre:")#3
print("Hola, " + nombre)

print(((3+2)/(2*5))**2)#4

horasTrabajadas= float(input("Ingrese las horas trabajadas"))#5
costeHora= float(input("ingrese lo que gana por la hora de trabajo"))
pago= horasTrabajadas * costeHora
print("esto es lo que ganara por su tiempo trabajando,: "+str (pago))


n= int(input("Ingrese un numero entero positivo"))#6
suma=  n * (n+1) / 2
print("La sumatoria de todos los enteros desde 1 hasta" +str(n)+" es" +str(suma))

peso= float(input("Ingrese su peso en kg"))#7
estatura= float(input("Ingrese su estatura en metros "))
imc= peso / estatura**2
print("tu imc es:" +str(imc))

n1= int(input("ingrese el primer numero entero"))#8
n2= int(input("Ingrese su segundo numero"))
cociente= n1/n2
mod= n1%n2
print("el cociente de los dos numeros ingresados es:" +str(cociente))
print("el resto de la divison es:" +str(mod))

inversion= float(input("Cuanto va a invertir"))#9
ia= float(input("Ingrese el interes anual"))
tiempo= int(input("Ingrese cuantos años "))
mab= inversion * (1 + ia/100)**tiempo
print("El monto actual que tiene en su banco es:" +str(mab))

pv= int(input("ingrese el cantidad de payasos vendidos"))#10
mv= int(input("ingrese el cantidad de muñecas vendidas"))
pp= 112
pm=75
pesoPack= (pp * pv) + (pm * mv) 
print("El peso total de el paquete son de:", round(pesoPack, 2))


cuenta= float(input("ingrese el monto de su cuenta:"))#11
interes= 0.04
anio1= cuenta * (1+ interes)
anio2= cuenta * (1+ interes)**2
anio3= cuenta * (1+ interes)**3
print("Cantidad de ahorros tras el primer año: ", round(anio1, 2))
print("Cantidad de ahorros tras el segundo año:", round(anio2, 2))
print("Cantidad de ahorros tras el tercer año: ", round(anio3, 2))

panViejoVendido= int(input("Ingrese la cantidad de barras viejas vendidas:"))#12
precio= 3.49
descuento= 0.60
costo= panViejoVendido * precio * (1 - descuento)
print("El precio de una barra de pan es:", precio)
print("El descuento por un pan viejo es: 60%")
print("El costo final por la compra de los panes viejos comprados es:", round(costo,2))


