#Haz un programa que lea una lista dado su tamaño e imprima el segundo elemento (si existe).
#Input:
#4
#h
#l
#v
#e
#Output: Tamaño de la secuencia 4 y segundo elemento: l

var_input_sequence = int(input("Introduce el largo de la secuancia: "))
var_lista = []

for i in range (0,var_input_sequence):
    var_sequence = input("Introduce la secuencia: ")
    var_lista.append(var_sequence)
if len(var_lista) > 1:
    print("Tamaño de la secuencia {} y el segundo elemento: {}".format(var_input_sequence,var_lista[1]))
    
#Haz un programa que lea una secuencia no vacía de enteros acabada en -1, y que escriba cuántos son iguales al último.
#Input: 3 4 -2 3 -7 3 -1
#Output: Existen 2 elementos iguales al último elemento

var_input_sequence1 = int(input("Introduce los valores de la secuencia: "))
lista_sequence_1 = []

while var_input_sequence1 != -1:      
        lista_sequence_1.append(var_input_sequence1)
        var_input_sequence1 = int(input("Introduce los valores de la secuencia: "))
last_value = lista_sequence_1[-1]
counter = lista_sequence_1.count(last_value) - 1

print("Existen {} elementos iguales al último elemento".format(counter))

#Haz un programa que lea secuencias de enteros acabada en -1, y que escriba cada una invirtiendo la orden de sus elementos.
#Input: 3 -4 -5 6 -1
#Output: [6, -5, -4, 3]

var_input_reverse = int(input("Introduce el largo de la secuencia: "))
list_reverse = []

while var_input_reverse != -1:
    list_reverse.append(var_input_reverse)
    var_input_reverse = int(input("Introduce el largo de la secuencia: "))

list_reverse.reverse()

print(list_reverse)

#Haz un programa que lea n palabras, y que escriba cada una invirtiendo la orden de sus caracteres.
#Input: 
#hola
#adios
#hasta pronto
#hasta luego
#Output: ['aloh', 'soida', 'otnorp atsah', 'ogeul atsah']

var_input_word = int(input("Introduce la cantidad de palabras: "))
list_word = []

for i in range(0,var_input_word):
    var_word = input("Introduce una palabra: ")
    list_word.append(var_word[::-1])
print(list_word)

#Haz un programa que lea una secuencia de números mientras sean positivos y que escriba la media.
#Input: 4 10 5 12 -1
#Output: 7.75

var_input_postive = int(input("Introduce el largo de la secuencia: "))
list_positive = []

while var_input_postive > 0:
    var_input_postive = int(input("Introduce los numeros de la secuencia: "))
    list_positive.append(var_input_postive)
    list_mean = sum(list_positive)/len(list_positive)
print(list_mean)

#Haz un programa que devuelva la concatenación de v1 y v2, v1 y v2 son dos listas de tamaño n y m. Es decir, hay que devolver un vector que tenga los elementos de v1 seguidos de los elementos de v2.
#Input:
#3
#2
#a b c
#d e
#Output: ['a', 'b', 'c', 'd', 'e']
 
var_int_sec1 = int(input("Introduce el largo de la primer secuencia: "))
var_int_sec2 = int(input("Introduce el largo de la segunda secuencia: "))

list_2 = []
for i in range(0,var_int_sec1):
    var_sec1 = input("Introduce los valores de la primer lista: ")
    list_2.append(var_sec1)

list_3 = []
for i in range(0,var_int_sec2):
    var_sec2 = input("Introduce los valores de la segunda lista: ")
    list_3.append(var_sec2)

list_2.extend(list_3)

print(list_2)

#Haz un programa que almacene en una lista los siguientes precios, 50, 75, 46, 22, 80, 65, 8, y muestre por pantalla el menor y el mayor de los precios.
#Input: [50, 75, 46, 22, 80, 65, 8]
#Output: 8 80

list_mayor_menor = [50,75,46,22,80,65,8]

print(max(list_mayor_menor))
print(min(list_mayor_menor))
 
#Haz un programa que almacene las asignaturas de un curso (por ejemplo Matemáticas, Física, Química, Historia y Lengua) en una lista y la muestre por pantalla.   
#Input: ['Matemáticas', 'Física', 'Química', 'Historia', 'Lengua']
#Output:
#Matemáticas
#Física
#Química
#Historia
#Lengua   

var_signatures = ['Matemáticas', 'Física', 'Química', 'Historia', 'Lengua']
for i in var_signatures:
    print(i)

#Haz un programa que almacene en una lista los números del 1 al 10 y los muestre por pantalla en orden inverso separados por comas.
#Input: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#Output: 10, 9, 8, 7, 6, 5, 4, 3, 2, 1

list_range = list(range (0,11))

list_range.reverse()

chain = " "

for i,e in enumerate (list_range):
    if i == 0:
        chain += str(e)
    else:
        chain += ", {}".format(e)
print(chain)

#Haz un programa que concatene dos listas del mismo tamaño n alternando elementos de una lista y otra.
#Input:
#3
#a c e
#b d f
#Output: ['a', 'b', 'c', 'd', 'e', 'f']

var_input_firstlist = int(input("Introduce el largo de las listas"))

list_first = []

for i in range (0,var_input_firstlist):
    list_input = input("Coloque los valores de su primer lista: ")
    list_first.append(list_input)

list_second = []

for i in range (0,var_input_firstlist):
    list_input_second =  input("Coloque los valores de su segunda lista: ")
    list_second.append(list_input_second)
    
list_final = []

for i in range(0,var_input_firstlist):
    list_final.append(list_first[i])
    list_final.append(list_second[i])

print(list_final)  
    
#Haz un programa que itere ambas listas de tamaños n y m (siendo n y m números distintos )simultáneamente e imprima sus elementos.
#Input:
#1
#3
#a
#b c d
#Output:
#a
#b
#c
#d

list_input = int(input("Introduce el largo de la primer lista: "))
list_input_sec = int(input("Introduce el largo de la segunda lista: "))    

list_one = []
for i in range (0,list_input):
    input_one = input("Introduce los valores de tu primer lista: ")
    list_one.append(input_one)

list_two = []
for i in range (0,list_input_sec):
    input_two = input("Introduce los valores de tu segunda lista: ")
    list_two.append(input_two)

iter_one = 0
iter_two = 0

while iter_one < len(list_one) or iter_two < len(list_two):
    if iter_one < len(list_one):
        print(list_one[iter_one])
    if iter_two < len(list_two):
        print(list_two[iter_two])
        
    iter_one += 1
    iter_two += 1
    
#Haz un programa que añada un nuevo elemento 60 a la lista [10, 50, 40, 20, 30] después de un elemento especificado por el usuario. 
#Si el elemento introducido no está presente en la lista debe mostrar el mensaje: 'Elemento no presente en la lista'.
#Input: 
#[10, 50, 40, 20, 30]
#20
#Output: [10, 50, 40, 20, 60, 30]

new_list = [10, 50, 40, 20, 30]

new_list_input = int(input("Proporcione un valor: "))

if new_list_input in new_list:
    index = new_list.index(new_list_input)
    new_list.insert(index + 1,60)
    print(new_list)
else:
    print("Elemento no presente en la lista")
    
#Haz un programa que elimine todas las apariciones de un elemento específico introducido por el usuario de la lista [10, 50, 40, 20, 60, 30].
#Input:
#[10, 50, 40, 20, 60, 30]
#30
#Output: [10, 50, 40, 20, 60]

list_delete = [10, 50, 40, 20, 60, 60, 30]

list_input_delete = int(input("Proporcione un valor: "))

number_to_remove = list_input_delete

while list_input_delete in list_delete:
    list_delete.remove(number_to_remove)
print(list_delete)

