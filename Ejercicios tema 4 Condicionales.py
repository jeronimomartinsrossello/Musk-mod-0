#Haz un programa que lea dos palabras y que indique el orden lexicográfico. Escribe en una línea indicando si a < b, a > b o a = b. Ejemplo: a = Anna, b = Javier, Anna < Javier.
#Input: 'Anna' 'Javier'
#output: Anna < Javier

a = input("Palabra uno:")
b = input("Palabra dos:")

if a < b:
    print("{} < {}".format(a,b))
elif a > b:
    print("{} < {}".format(b,a))
else:
    print("{} es = {}".format(a,b))
#Haz un programa que lea una letra y que indique por pantalla si es una mayúscula, si es una minúscula, si es una vocal, y si es una consonante.
#Input: 'Z'
#Output:
    
#Z es consonante
#Z es mayuscula

var_letra = input("Letra 1:")

if var_letra.isupper():
    print("La letra {} es mayuscula".format(var_letra))
else:
    print("La letra {} es minuscula".format(var_letra))

if var_letra in ["a","e","i","o","u"] or var_letra in ["A","E","I","O","U"]:
    print("La letra {} es vocal".format(var_letra))
else:
    print("La letra {} es consonante".format(var_letra))

#Haz un programa que lea un entero que representa una temperatura en grados Celsius, y que diga si hace calor, 
# si hace frío, o si se está bien. Suponed que hace calor si la temperatura es más alta que 30 grados, que hace frío si es más baja que 10 grados, y que se está bien en otro caso.
#Input: 25
#Output: 'Se está bien'

Temperatura_Celsius = int(input("La temperatura es: "))

if Temperatura_Celsius > 30:
    print("hace calor")
elif Temperatura_Celsius <= 30 and Temperatura_Celsius >= 10:
    print ("se esta bien")
else: 
    print("hace frio")

#Haz un programa que, dados dos intervalos, calcule el intervalo correspondiente a la intersección o indique que esta es vacía.
#Input:
#20 30
#10 20
#Output: [20, 20] 

valor_1_intervalo_1 = int(input("Valor 1 del intervalo 1: "))
valor_2_intervalo_1 = int(input("Valor 2 del intervalo 1: "))

valor_1_intervalo_2 = int(input("Valor 1 del intervalo 2: "))
valor_2_intervalo_2 = int(input("Valor 2 del intervalo 2: "))

inicio_intereseccion = valor_1_intervalo_1
if valor_1_intervalo_2 > valor_1_intervalo_1:
    inicio_interseccion = valor_1_intervalo_2

final_interseccion = valor_2_intervalo_1
if valor_2_intervalo_2 < valor_2_intervalo_1:
    final_interseccion = valor_2_intervalo_2

if final_interseccion > inicio_interseccion:
    print("[{},{}]".format(inicio_interseccion,final_interseccion))
else:
    print("[]")
    
#Haz un programa que indique si un año es bisiesto o no. Un año bisiesto tiene 366 días. Después de la reforma gregoriana, los años bisiestos 
# son los múltiplos de cuatro que no acaban en dos ceros, y también los acabados en dos ceros tales que el número que queda después de sacar 
# los dos ceros finales es divisible por cuatro. Así, 1800 y 1900, a pesar de ser múltiples de cuatro, no fueran bisiestos; en cambio, 2000 lo fue.
#Input: 2000
#Output: 'Bisiesto'

var_bisiesto = int(input("Introduce un año: "))


if var_bisiesto % 4 == 0 and ( var_bisiesto % 400 == 0 or var_bisiesto % 100!= 0):
    print("{} es bisiesto".format(var_bisiesto))
else:
    print("{} no es bisiesto".format(var_bisiesto))
    
#Haz un programa que añada un segundo en una hora del día, dadas sus horas, minutos y segundos.
#Input:
#3
#5
#59
#Output: h: 3, m: 6, s: 0

#intente hacer una logica para que solo se puedan colocar valores logicos para las horas y los minutos, pero no pude

var_horas = int(input("Ingresa las horas(entre 0 y 23): "))    
var_minutos = int(input("Ingresa los minutos(entre 0 y 59): "))
var_segundos = int(input("Ingresa los segundos(entre 0 y 59): "))

if var_segundos + 1  >= 59:
    var_segundos = 0
    var_minutos += 1
    if var_minutos  >= 59:
        var_minutos = 0
        var_horas += 1
else: 
    var_segundos += 1
print("h{},m{},s{}".format(var_horas,var_minutos,var_segundos))

#Haz un programa que lea un real x≥0 y que escriba ⌊x⌋ (la parte entera inferior de x), ⌈x⌉ (la parte entera superior de x), y el redondeo de x.
#Input: 4.8
# Output: ⌊x⌋: 4, ⌈x⌉: 5, redondeo: 5
    
num_real = float(input("Introduce un numero real: "))
if num_real == int(num_real):
    print("La parte inferior es: {}", "La parte superior es: {} ", "El redondeo es: {}".format(num_real,num_real,num_real))
if num_real == float(num_real):
    num_real_inferior = int(num_real)
    num_real_superior = int(num_real + 1)
    num_real_redondeo = round(num_real)
print("La parte inferior es: {} , La parte superior es: {} , El redondeo es: {}".format(num_real_inferior,num_real_superior,num_real_redondeo))


