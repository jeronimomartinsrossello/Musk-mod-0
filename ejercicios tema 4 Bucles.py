#Bucles

#Haz un programa que lea dos números a y b, y que escriba todos los números enteros a y b. Debe cumplirse que a < b. En caso que a > b, escribe los número de manera descendente.
#Input: 10 4
#Output:
#10
#9
#8
#7
#6
#5
#4

var_uno = int(input("Inroduce un numero entero: "))
var_dos = int(input("Introduce un numero entero diferente: "))

if var_uno > var_dos:
    for x in range(var_uno,var_dos - 1,- 1):
        print(x)
else:
    for i in range(var_uno,var_dos + 1):
        print(i)
        
#Haz un programa que lea una secuencia de 10 números y que escriba la media.
#Input: 1 2 3 4 5 6 7 8 9 10
#Output: 'Media: 5.5'

#aqui me volvi loco intentando calcular la media usando el metodo mean(), hasta que me di cuenta que es exclusivo de numpy

valor_sumatoria = 0
for i in range(0,10):
    var_mean = int(input("Introduce un numero entero: "))
    valor_sumatoria += var_mean
    
print("Media = {}".format(valor_sumatoria/10))

#Haz un programa que dada una lista de naturales de tamaño n, indique la posición del primer número par.
#Input:
#4

#3
#5
#8
#Output: Primero numero par 8 en la posición: 2
        
var_largo_secuencia = int(input('Introduce el tamaño de la secuencia a leer: '))

if var_largo_secuencia > 0:
    lista = []
    for position in range(0, var_largo_secuencia):
        odd_values = int(input('Introduce un número:'))
        lista.append(odd_values)
    for position in range(var_largo_secuencia):
        if lista[position] % 2 == 0:
            print("Primer numero par es {} en la posicion {}".format(lista[position],position))
            break
    
#Haz un programa que lea un número n y que escriba la “tabla de multiplicar” de n.
#Input: 4
#Output:

#4 x 0 = 0
#4 x 1 = 4
#4 x 2 = 8
#4 x 3 = 12
#4 x 4 = 16
#4 x 5 = 20
#4 x 6 = 24
#4 x 7 = 28
#4 x 8 = 32
#4 x 9 = 36
#4 x 10 = 40

n = int(input("Factor a multiplicar: "))
for i in range(0,11):
    x = n * i
    print("{} x {}: {}".format(n,i,x))

#Haz un programa que lea un número y que lo escriba del revés.
#Input: 456
#Output: 654

var_reverse = int(input("Introduce un numero: "))

list_reverse= " "

while var_reverse > 0:
    
    list_reverse += str(var_reverse % 10)
    
    var_reverse = var_reverse //10

print(list_reverse)

#Haz un programa que lea un número y que escriba el número de dígitos.
#Input: 45678
#Output: '45678 tiene 5 dígitos'

var_digits = int(input("Introduce un numero entero: "))
var_digits_1 = var_digits
counter_1 = 0
while var_digits > 0:
    var_digits = var_digits // 10
    counter_1 += 1
print("{} tiene {} digitos".format(var_digits_1,counter_1))
    
#Haz un programa que diga si un natural n es capicua o no.
#Input: 343
#Output: '343 es capicua'
#aca uso la misma logica que en el anterior para cortar los numeros y generar un numero nuevo que sera capicua si es igual al numero original

var_int_capicua = int(input("Introduce un numero: "))
var_valor = var_int_capicua
list_capicua = " "

while var_int_capicua > 0:
    
    list_capicua += str(var_int_capicua % 10)
    
    var_int_capicua = var_int_capicua //10
    
if var_valor == int(list_capicua):
    print("{} es capicua".format(var_valor))
else:
    print("{} no es capicua".format(var_valor))
    
#Haz un programa que dada una secuencia de años acabada en 0 nos diga cuántos hay del siglo 20.
#Input: 1950 1900 2000 1910 1800 0
#Output: Existen 3 años que pertenecen al siglo XX

var_SXX = int(input("Introduce la secuencia de numeros: "))
counter = 0

while var_SXX != 0:
    if var_SXX // 100 == 19:
        counter += 1
    var_SXX = int(input("Introduce la secuencia de numeros: "))
print("Existen {} años que pertencen al siglo XX".format(counter))
    

#Haz un programa que reciba una secuencia de naturales de tamaño n y nos devuelva cuál es el primer natural que tiene un valor inferior al primer natural leído.
#Input: 
#5
#3 4 1 6 7
#Output: El primer natural inferior a 3 es 1


var_input_natural = int(input('Introduce el tamaño de la secuencia:  '))
list_naturales = []

for i in range(0,var_input_natural):
    var_inferiores = int(input("Introduce un natural: "))
    list_naturales.append(var_inferiores)

numero_inicial = list_naturales[0]

for num in list_naturales:
    if num < numero_inicial:
        print("El primer natural inferior a {} es {}".format(numero_inicial,num))
        break
    
#Haz un programa que cuente cuántos valores hay en una secuencia de enteros acabada en 0.
#Input: 1 2 3 4 0
#Output: La secuencia tiene 4 elementos    

var_input_sequence = int(input("Introduce un valor: "))
var_sequence = 0
while var_input_sequence != 0:
    var_sequence += 1
    var_input_sequence = int(input("Introduce un valor: "))
print("La secuencia tiene {} elementos".format(var_sequence))

#Haz un programa que devuelva el máximo de una secuencia de temperaturas acabada en 1000.
#Input: 45 34 23 34 50 35 1000
#Output: El máximo de la secuencia es 50

var_input_temperature = int(input("Coloque una temperatura: "))
var_temperature = 0

while var_input_temperature != 1000:
    if var_input_temperature > var_temperature:
        var_temperature = var_input_temperature 
    var_input_temperature = int(input("Coloque una temperatura: "))
print("El maximo de la secuencia es {}".format((var_temperature)))

#Haz un programa que dada una secuencia de valores acabada en 0 compruebe que ningún valor supera 50.
#Input: 30 50 40 51
#Output: 'Existe un elemento en la secuencia que supera el valor 50'

var_input_values = int(input("Ingresa un valor: "))
var_value = 0
while var_input_values != 0:
    if var_input_values > 50:
        break
    var_input_values = int(input("Ingresa un valor: "))
if var_input_values > 50:
        print("Hay un valor que supera al valor 50")
else:
        print("No hay ningun valor que supere al valor 50")
        
#Haz un programa que dada una secuencia de valores acabada en 0 compruebe que ningún valor supera 50 y que no hay más de tres que superen 40.
#Input: 50 43 42 21 0
#Output:
#Ningún elemento en la secuencia supera el valor 50
#No existen mas de tres elementos en la secuencia que superan el valor 40

var_naturals = int(input("Introduce un valor: "))
valor_1 = 0
valor_2 = 0
counter_2 = 0
while var_naturals != 0:
    
    if var_naturals > 50:
        valor_1 = True
        break
        
    if var_naturals > 40:
        counter_2 +=1
        
    if counter_2 > 3:
        valor_2 = True
        break
        
    var_naturals = int(input("Introduce un valor: "))
    
if valor_1 == True:
    print("Algun elemento supera el valor 50")
else:
    print("Ningun elemento supera el valor 50")
if valor_2 == True:
    print("Existen mas de tres elementos en la secuencia que superan el valor 40")
else:
     print("No existen mas de tres elementos en la secuencia que superan el valor 40")


#Haz un programa que dada una secuencia de valores acabada en 0 diga si hay más positivos o negativos.
#Input: -1 2 -4 5 6 0
#Output: Existe un número mayor de positivos que de negativos en la secuencia.

var_input_posneg = int(input("Introduce un numero: "))
var_pos = 0
var_neg = 0

while var_input_posneg != 0:
    if var_input_posneg > 0:
        var_pos +=1
    if var_input_posneg < 0:
        var_neg +=1
    var_input_posneg = int(input("Introduce un numero: "))
if var_pos > var_neg:
    print("Existe un numero mayor de positivos que de negativos en la secuencia")
else:
    print("Existe un numero mayor de negativos que de positivos en la secuencia")
    
#Haz un programa que dada una secuencia de valores enteros acabada en 0 diga cuál es el número que hay antes de primer negativo encontrado.
#Input: 4 -1
#Output: 4

var_input_primerneg = int(input("Introduce un entero: "))
negative = 0

while var_input_primerneg != 0:
    if var_input_primerneg < 0:
        break
    var_new_primerneg = int(input("Introduce un entero: "))
    negative = var_input_primerneg
    var_input_primerneg = var_new_primerneg
print("El primer numero antes de un negativo es: {}  ".format(negative))

#Haz un programa que dada una secuencia de valores enteros acabada en 0 diga cuántos son múltiples del primero.
#Input: 3 9 12 4 0
#Output: 'Existen 2 múltiples de 3'

var_input_multiplos = int(input("Introduce un numero: "))
counter_mult = 0
var_inicial = var_input_multiplos

while var_input_multiplos != 0:
    var_input_multiplos = int(input("Introduce un numero: "))
    if var_input_multiplos % var_inicial == 0:
        counter_mult += 1
    
print("Existen {} multiples de {}".format(counter_mult,var_inicial))

#Haz un programa que lea varias descripciones de rectángulos y de círculos, y que para cada una escriba el área correspondiente. 
# La entrada empieza con un número n, seguido de n descripciones. Si es de un rectángulo, se tiene la palabra “rectángulo” 
# seguida de dos reales estrictamente positivos que indican la longitud y la anchura. Si es de un círculo, 
# se tiene la palabra “círculo” seguida de un real estrictamente positivo que indica el radio.
#Input:
    
#2
#rectangulo
#10 5
#circulo
#4
    
#Output:
    
El rectangulo tiene area 50.0
El circulo tiene area 50.26548245743669

import math
 
var_entrada = int(input("Introduce un numero: "))
var_figura = input("Introduce una descripcion: ")

if var_figura == "rectangulo" or var_figura == "Rectangulo":
    var_rectangulo_ancho = int(input("Introduce el ancho del rectangulo: "))
    var_rectangulo_largo = int(input("Introduce el largo del rectangulo: "))
    area_rec = var_rectangulo_ancho * var_rectangulo_largo
    print("El area del rectangulo es: {}".format(area_rec))

else: 
    var_circulo_radio = int(input("Introduce el radio del circulo: "))
    area_circ = math.pi* var_circulo_radio**2
    print("El area del circulo es:{}".format(area_circ))
    
#Haz un programa que lea un natural n, y que escriba el resultado de la suma siguiente: 1^2 + 2^2 + … + (n−1)^2 + n^2 y el aspecto de la secuencia.
#Input: 4
#Output: 'El resultado de la secuencia 0^2 + 1^2  + 2^2  + 3^2  + 4^2  es 30'

import math

secuencia_input = int(input("Introduce un numero natural: "))
var_secuencia = " "
lista = []
for x in range (secuencia_input + 1):
    i = x**2
    lista.append(i)
    valor_final = sum(lista)
    if x != 0:
        var_secuencia += " + {}*{}".format(i,2)
    else:
        var_secuencia += " {}*{}".format(i,2)
        
print("El resultado de la secuencia {} es {} ".format(var_secuencia,valor_final))
