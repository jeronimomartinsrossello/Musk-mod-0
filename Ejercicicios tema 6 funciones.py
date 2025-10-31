#Haz un programa que cree una función en Python que dada una secuencia devuelva únicamente los números pares.
#Input: [5, 7, 3, 4, 2, 1]
#Output: [4, 2]

def odd (valores):
    lista = []
    for i in valores:
        if i % 2 == 0:
            lista.append(i)
    return lista

valores = [5, 7, 3, 4, 2, 1]
listado = odd(valores)
print (listado)

#Haz un programa que cree una función con longitud variable de argumentos.
#Input: func1(20, 40, 60)
#Output:
#20
#40
#60
    
def variable_function (*args):
    for i in args:
        return(i)
    
print(variable_function(20,30,40,50,60,70))

#Haz un programa que devuelva múltiples valores desde una función. Crea la función calculaion() de modo que pueda aceptar dos variables y calcular sumas y restas. 
# Además, debe devolver tanto la suma como la resta en una sola llamada.
#Input: 40 10
#Output: 50 30
    
def calculaion (var_1,var_2):
    suma = var_1 + var_2
    resta = var_1 - var_2
    
    return (suma, resta)

#Haz un programa que cree una función con un argumento por defecto. Crea una función show_employee() usando las siguientes condiciones.
#-Debe aceptar el nombre y el salario del empleado y mostrar ambos.
#-Si falta el salario en la llamada de función, asigne el valor predeterminado 9000 al salario.
#Input:
#showEmployee("Ben", 12000)
#showEmployee("Jessa")
#Output:
#Name: Ben salary: 12000
#Name: Jessa salary: 9000

def show_employee(name, salary = 9000):
    print("Name":,name,"salary":salary)

(show_employee(Ben,12000))
(show_employee(Jessa,))

#Haz un programa que cree una función interna para calcular la suma de la siguiente manera: 
# Crea una función externa que acepte dos parámetros, a y b. 
# Crea una función interna dentro de una función externa que calculará la suma de a y b. 
# Por último, una función externa que sumará 5 en la suma y la devolverá.
#Input: 5 10
#Output: 20

def func_externa (a,b):
    var_division = a / b
    def suma(a,b):
        a + b
        print(a + b + 5)
    suma_final = suma(a,b)
    
    return suma_final + 5
    
func_externa(10,5)

#Haz un que cree una función que escriba el cuadrado y la raíz cuadrada de una secuencia 
# de naturales.
#Input: [10, 4, 1, 15]
#Output:
#[100, 16, 1, 225]
#[3.1622776601683795, 2.0, 1.0, 3.872983346207417]

def square_function (lista):
    lista_cuadrados = []
    for values in lista:
        lista_cuadrados.append(values ** 2)
    return (lista_cuadrados)
 
def raiz_function(lista):   
    lista_raices = []
    for values in lista:
        lista_raices.append(values ** 0.5)
    return(lista_raices)

square_function ([10,4,1,15])
raiz_function ([10,4,1,15])

#Haz un programa que cree una función que deje a, b y c ordenados de pequeño a grande. 
# Por ejemplo, si a =7, b = −3 y c = 1, los valores después de la llamada deben ser 
# a =−3, b = 1 y c = 7.

#Input: 7 -3 1
#Output: -3 1 7

lista = [7,-3,1]
def ordered_function (lista):
    lista_sorted = sorted(lista)
    return lista_sorted

print(ordered_function(lista))
    
