#Haz una programa que invierta una tupla.
#Input: (10, 20, 30, 40, 50)
#Output: (50, 40, 30, 20, 10)

var_tupla = (10, 20, 30, 40, 50)
var_tupla = var_tupla[::-1]
print(var_tupla)

#Haz un programa que acceda al valor 15 de la tupla.
#Input: ("Naranja", [10, 20, 30], (5, 15, 25))
#Output: 15

var_tuple = ("Naranja", [10, 20, 30], (5, 15, 25))
var_tuple = var_tuple[2][1]
print(var_tuple)

#Haz un programa que declare una tupla con un solo elemento 10.
#Input: 
#Output: (10, )

var_tupla_diez = (10,)
print(var_tupla_diez)

#Haz un programa que descomponga la tupla en 4 variables.
#Input:  (10, 20, 30, 40)
#Output:
#10
#20
#30
#40

var_tupla_cuatro = (10, 20, 30, 40)
var_1,var_2,var_3,var_4 = var_tupla_cuatro
print(var_1)
print(var_2)    
print(var_3)
print(var_4)

#Haz un programa que intercambie dos tuplas en Python.
#Input: 
#t1 = (1, 2)
#t2 = (3, 4)
#Output:
#t1 = (3, 4)
#t2 = (1, 2)

var_tuple_one = (1,2)
var_tuple_two = (3,4)

var_tuple_one,var_tuple_two = var_tuple_two,var_tuple_one

print(var_tuple_one)
print(var_tuple_two)

#Haz un programa que copie elementos específicos de una tupla a una nueva tupla.
#Input: t1 = (11, 22, 33, 44, 55, 66)
#Output: t2: (44, 55)

var_tuple_acopiar = (11, 22, 33, 44, 55, 66)
var_tuple_copia = var_tuple_acopiar[3:5]

print(var_tuple_copia)

#Haz un programa que modifique una tupla.
#Input: t1 = (11, [22, 33], 44, 55)
#Output: t1: (11, [222, 33], 44, 55)

var_tuple_modify = (11, [22, 33], 44, 55)
var_new_tuple = (tuple(list(var_tuple_modify[1][0]=222)))

print(var_new_tuple)

#Ordena una tupla de tuplas por el 2º elemento.
#Input: t1 = (('a', 23),('b', 37),('c', 11), ('d',29))
#Output: t1 =(('c', 11), ('a', 23), ('d', 29), ('b', 37))
    
from operator import itemgetter
var_tuple_disordered = (('a', 23),('b', 37),('c', 11), ('d',29))
var_tuple_ordered = tuple(sorted(var_tuple_disordered, key = itemgetter(1)))
print(var_tuple_ordered)

#Haz un programa que cuente el número de apariciones del elemento 50 de una tupla.
#Input: (50, 10, 60, 70, 50)
#Output: 2

var_tuple_count = (50, 10, 60, 70, 50)
print(var_tuple_count.count(50))

#Haz un programa que compruebe si todos los elementos de la tupla son iguales.
#Input: (45, 45, 45, 45)
#Output: 'Son todos los elementos iguales'

var_tuple_equals = (45, 45, 45, 45)

counter = 1

while len(var_tuple_equals) > counter and var_tuple_equals[0] == var_tuple_equals[counter]:
    counter += 1
if counter == len(var_tuple_equals):
    print("Todos los elementos son iguales")
else:
    print("No todos los elementos son iguales")