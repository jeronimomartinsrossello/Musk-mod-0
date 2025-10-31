#Haz un programa que lea una secuencia de caracteres acabada en punto y que escriba cuántas letras ‘a’ contiene.
#Input: Hoy hace un buen día
#Output: La secuencia contiene 2 as

var_input_phrase = input("Escribe una frase: ")
counter = 0
while var_input_phrase[-1] == ".":
    for val_a in var_input_phrase:
        if val_a == "a":
            counter += 1
    print("La frase tiene {} letras a".format(counter))
    break
else:
    print("La frase debe finalizar en punto")
#Haz un programa que encuentre todas las apariciones de una subcadena en una cadena dada.
#Input: Mi mamá me mima
#Output: La subcadena mi aparece 2 en mi mamá me mima

var_input_chain = input("Escribe una frase: ")
var_input_subchain = input("Escibre una subcadena: ")

counter1 = var_input_chain.count(var_input_subchain)

print("La subcadena {} aparece {} en {}".format(var_input_subchain,counter1,var_input_chain))

#Haz un programa que invierta una cadena dada.
#Input: hola y adios
#Output: soida y aloh
 
var_input_reverse = input("Introduce una frase: ")

var_reverse = var_input_reverse[::-1]

print(var_reverse)

#Haz un programa que divida una cadena en guiones.
#Input: 'hola-y-adios'
#Output: 
#hola 
#y
#adios

var_input_guiones = input("Introduce una frase separada por guiones: ")

var_guiones = var_input_guiones.split("-")

for val_gui in var_guiones:
    print(val_gui)

#Haz un programa que añada una nueva cadena en medio de una cadena dada.
#Input: 'hola hola'
#Output: 'hola adioshola'

var_input_chain1 = input("Introduce una cadena: ")
var_input_middlechain1 = input("Introduce una cadena: ")

middle = int(len(var_input_chain1) / 2)
var_middle = var_input_chain1[:middle:]

var_middle += var_input_middlechain1

var_middle += var_input_chain1[middle:]

print(var_middle)


#Haz un programa que encuentre la última posición de una subcadena dada.
#Input: mi casa, tu casa
#Output: La segunda cadena empieza en la posición 12

var_input_mainchain = input("Introduce la cadena principal: ")
var_input_subchain2 = input("Introduce la subcadena: ")

position = var_input_mainchain.rfind(var_input_subchain2)

print("La segunda cadena empieza en la posicion {}".format(position))

#Haz un programa que elimine cadenas vacías de una lista de cadenas.
#Input: 'Esta cadena tiene espacios en blanco'
#Output: 'Estacadenatieneespaciosenblanco'

var_input_empty = input("Introduce una cadena: ")

var_empty = var_input_empty.strip()
var_empty = var_empty.replace(" ","")

print(var_empty)

#Haz un programa que elimine símbolos especiales / signos de puntuación de una cadena.
#Input: '*Hoy hace & un@ día'
#Output: 'Hoy hace  un día'
#En este ejercicio busque info en google porque no encontre la respuesta en los apuntes y videos(y no quise ver la resolucion de ejercicios, no se si es una buena practica)
import re

var_input_noncharacters = input("Introduce una frase: ")

var_noncharacters = re.sub(r'[^\w\s]', '', var_input_noncharacters)

print(var_noncharacters)

#Haz un programa que encuentre palabras con letras y números.
#Input: 'hoy25 hace un b4uen5 día'
#Output: 'hoy25 b4uen5'

import re
var_input_alphanum = input("Introduce una frase con alfanumericos: ")

lista_alphanum = []

var_alphanum = var_input_alphanum.split()

for palabra in var_alphanum:
    if re.search (r'[a-zA-Z]', palabra) and re.search(r'\d', palabra):
        lista_alphanum.append(palabra)
print("Las palabras que contienen numeros y letras son: {}".format(lista_alphanum))

#Haz un programa que sustituya cada símbolo especial por # en la siguiente cadena.
#Input: 'hoy* h$ace un b&uen dia@'
#Output: 'hoy# h#ace un b#uen dia#'

import re

var_input_numeral = input("Introduce una frase: ")

# Reemplazar solo los caracteres no alfanuméricos (ni letras, ni números, ni espacios) por '#'
var_numeral = re.sub('[^\w\s]', '#', var_input_numeral)

print(var_numeral)

