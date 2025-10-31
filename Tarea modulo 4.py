# Crea una clase Staff con los atributos role, depty salary. 
# Crea una clase Profesor que herede de la clase anterior y que además tenga como atributos nombre y edad.
# Haz que sea posible instanciar un profesor dándole valor a todos los atributos.

class Staff:
    def __init__(self,role,depty,salary):
        self.role = role
        self.depty = depty
        self.salary = salary
        
class Profesor(Staff):
    def __init__(self, role: str, depty: str, salary: float ,nombre: str ,edad: int):
        super().__init__(role, depty, salary)
        self.nombre = nombre
        self.edad = edad
        
Profesor1 = Profesor("Profesor de matematica", "Ciencias exactas", 22510, "Martin Miguel de Guemes",27)

print(Profesor1.nombre)

# Representa el siguiente diagrama con sus clases, atributos y métodos correspondientes.
# Cada método display debe imprimir el nombre de la clase, atributos y valores de la instancia en ese momento. 
# Ejemplo: In dispIaymethodofParent1x=10

class Padre:
    def __init__(self, valor_padre):
        self.valor_padre = valor_padre
    
    def display(self):
        print(f"Padre value = {self.valor_padre}")
        
class Madre:
    def __init__(self, valor_madre):
        self.valor_madre = valor_madre
    
    def display(self):
        print(f"Madre value = {self.valor_madre}")

class Hija(Padre,Madre):
    def __init__(self, valor_padre, valor_madre, valor_hija):
        Padre.__init__(self, valor_padre)  
        Madre.__init__(self, valor_madre)  
        self.valor_hija = valor_hija  
    
    def display(self):
        Padre.display(self)  
        Madre.display(self)  
        print(f"Hija value = {self.valor_hija}")


Hija1 = Hija(10, 20, 30)


Hija1.display()

# Crea una clase Car que herede de Vehicle y que sobreescriba los métodos max speed() y change gear(). 
# Instancia dos objetos de cada clase y compruebaque la salida de cada método es distinta

class Vehicle:
    def __init__(self,name,color,price):
        self.name = name
        self.color = color
        self.price = price
        
    def show(self):
        print(f"Details: {self.name},{self.color},{self.price}")
        
    def max_speed(self):
        print("Vehicle max speed is 150")
        
    def change_gear(self):
        print("Vehicle change 6 gear")

class Car(Vehicle):
    def __init__(self, name, color, price):
        super().__init__(name, color, price)
    
    def max_speed(self):
        print("Vehicle max speed is 180")
        
    def change_gear(self):
        print("Vehicle change 4 gear")
        
Vehicle1 = Vehicle("Honda Accord", "negro",18000)
Vehicle1.show()
Vehicle1.max_speed()
Vehicle1.change_gear()

Car1 = Car("Fiat Cronos","blanco",20000)
Car1.show()
Car1.change_gear()
Car1.max_speed()

##--------------------------------------------------------------------------------------------------------------------------

# Dadas las siguientes clases con el output de sus respectivos métodos,
# crea una interfaz formal que las implemente.

# svm = SVM()
# svm.preprocess_data(data=None, y=None)
# svm.fit()
# svm.predict()

# dt = DecisionTree()
# dt.preprocess_data(data=None, y=None)
# dt.fit()
# dt.predict()

# output:

# Preprocessing data at SVM
# Training at SVM
# Evaluating at SVM
# Preprocessing data at DecisionTree
# Training at DecisionTree
# Evaluating at DecisionTree

from abc import abstractmethod
from abc import ABCMeta

class DataClass(metaclass = ABCMeta):
    
    @abstractmethod
    def preprocess_data(self,data= None, y= None):
        pass
    
    @abstractmethod
    def fit(self):
        pass
    
    @abstractmethod
    def predict(self):
        pass

class SVM (DataClass):
    def preprocess_data(self, data=None, y=None):
        print("Preprocessing data at SVM")
    
    def fit(self):
        print("Training at SVM")
        
    def predict(self):
        print("Evaluating at SVM")
        
class DecisionTree(DataClass):
    def preprocess_data(self, data=None, y=None):
        print("Preprocessing data at DecisionTree")
    
    def fit(self):
        print("Training at DecisionTree")
        
    def predict(self):
        print("Evaluating at DecisionTree")
        
        
# Repite el ejercicio anterior esta vez creando una interfaz informal

class DataClass:
    
    
    def preprocess_data(self,data= None, y= None):
        pass
        
    def fit(self):
        pass
    
    def predict(self):
        pass

class SVM (DataClass):
    def preprocess_data(self, data=None, y=None):
        print("Preprocessing data at SVM")
    
    def fit(self):
        print("Training at SVM")
        
    def predict(self):
        print("Evaluating at SVM")
        
class DecisionTree(DataClass):
    def preprocess_data(self, data=None, y=None):
        print("Preprocessing data at DecisionTree")
    
    def fit(self):
        print("Training at DecisionTree")
        
    def predict(self):
        print("Evaluating at DecisionTree")

# Crea una clase virtual llamada Algoritmo con los atributos nombre, tarea y aprendizaje que sea superclase de la clase BaseClassifier del problema anterior. 
# Comprueba con el método issubclass que Algoritmo es padre de BaseClassifier.


from abc import ABC, abstractmethod

class Algoritmo(ABC):
    def __init__(self,nombre,tarea,aprendizaje):
        self.nombre = nombre
        self.tarea = tarea
        self.aprendizaje = aprendizaje
        
    @abstractmethod
    def preprocess_data(self,data = None, y= None):
        pass
    
    @abstractmethod
    def fit(self):
        pass
    
    @abstractmethod
    def predict(self):
        pass
Algoritmo.register(DataClass)
    
class DataClass(Algoritmo):
    def __init__(self,nombre,tarea,aprendizaje):
          super().__init__(nombre,tarea,aprendizaje)
          
class SVM (DataClass):
    def preprocess_data(self, data=None, y=None):
        print("Preprocessing data at SVM")
    
    def fit(self):
        print("Training at SVM")
        
    def predict(self):
        print("Evaluating at SVM")
        
class DecisionTree(DataClass):
    def preprocess_data(self, data=None, y=None):
        print("Preprocessing data at DecisionTree")
    
    def fit(self):
        print("Training at DecisionTree")
        
    def predict(self):
        print("Evaluating at DecisionTree")
        
print(issubclass(DataClass,Algoritmo))

#---------------------------------------------------------------------------------------------------------------------------------------------------------------
# Escribe un script en Python para mostrar los distintos formatos de fecha y hora.

# a) Fecha y hora actuales
# b) Año actual
# c) Mes del año
# d) Numero de la semana del año
# e)Día de la semana(nombre)
# f)Dia del año
# g)Dia del mes
# h) Día de la semana(numero)

import datetime

print(f"Fecha y hora actuales: {datetime.datetime.now()}")
print(f"Año actual: {datetime.datetime.now().year}")
print(f"Mes del año: {datetime.datetime.now().month}")
print(f"Numero de la semana del año: {datetime.datetime.now().isocalendar()[1]}")
print(f"Dia de la semana: {datetime.datetime.now().strftime("%A")}")
print(f"Dia del año: {datetime.datetime.now().timetuple().tm_yday}")
print(f"Dia del mes: {datetime.datetime.now().timetuple().tm_day}")    
print(f"Dia de la semana: {datetime.datetime.now().weekday()}")

# Escribe un programa en Python para convertir una cadena a datetime

# INPUT: Jan 1 2014 2:43PM
# OUTPUT: 2014-07-01 14:43:00

from datetime import time

def formatear_cadena(cadena):
    formato_entrada = "%b %d %Y %I:%M%p"
    formato_final = "%Y-%m-%d %H:%M:%S"
    fecha_final = datetime.datetime.strptime(cadena, formato_entrada)
    return fecha_final.strftime(formato_final)

fecha = "Jan 1 2014 2:43PM"
fecha_formateada = formatear_cadena(fecha)

#Escribe un programa en Python para obtener la hora actual

from datetime import time

def hora_actual():
    print(f"Hora actual: {datetime.datetime.now().time()}")

hora = hora_actual()

#Escribe un programa en Python para restar 5 dias a la fecha actual

import datetime

def restar_dias():
    date = datetime.date.today()
    date_5dias = date - datetime.timedelta(days=5)
    print(f"Si a la fecha de hoy {date} restamos 5 dias seria {date_5dias}")
fecha = restar_dias()



# Escribe un programa en Python para convertir una cadena de marcas de tiempo unix en una fecha legible

# INPUT Unix timestamp string : 1284105682
# OUTPUT : 2010-09-10 13:31:22

import datetime

def convertor_unix(unix_stamp):
    timestamp = int(unix_stamp)
    objeto_time = datetime.datetime.fromtimestamp(timestamp)
    objeto_formateado = objeto_time.strftime("%Y-%m-%d %H:%M:%S")
    print(objeto_formateado)
    
unix = "1284105682"

obj_formateado = convertor_unix(unix)

#Escribe un programa en Python para sumar 5 segundos con la hora actual

import datetime

def sumar_segundos():
    hora_seg = datetime.datetime.now()
    hora_masseg = hora_seg + datetime.timedelta(seconds=5)
    print(f"La hora acutal sumados 5 segundos es {hora_masseg}")
    
objeto_1 = sumar_segundos()

#Escribe un programa para obtener el numero de la semana

def dia_semana():
    
    return (f"Dia de la semana: {datetime.datetime.now().weekday()}")

dia_hoy = dia_semana()
print(dia_hoy)

#Escribe un programa para seleccionar todos los domingos de un año determinado
import calendar

def domingos_años(año):
    domingos = []
    for mes in range(1,13):
        cantidad_dias_mes = calendar.monthrange(año,mes)[1]
        
        for dia in range (1, cantidad_dias_mes + 1):
            dias = datetime.date(año,mes,dia)
            if dias.weekday() == 6:
                domingos.append(dias)
    return domingos


# Escribe un programa en Python para contar el 
# numero de lunes del primer dia del mes desde 2015 hasta 2016

def lunes_2015_2016(año,mes):
    
    dia_semana, dias_del_mes = calendar.monthrange(año,mes)
    return dia_semana

for mes in range(1,13):
    primer_dia = lunes_2015_2016(2015,mes)
    if primer_dia == 0:
        print(f"El mes {mes} comenzo el dia lunes")
        
# Escribe un programa en Python para crear 12 fechas fijas a partir de una fecha especifiicada
# en un periodo determinado. La diferencia entre dos fechas sera de 20

def fecha_fija(año,mes,dia):
    lista = []
    fecha_inicial = datetime.date(año,mes,dia)
   
    for nueva_fecha in range(1,13):
        fecha_inicial += datetime.timedelta(days=20)
        lista.append(fecha_inicial.strftime("%Y-%m-%d"))
    return (lista)
    print(lista)    

fecha_fija(2018,5,1)

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Implementa una funcion generadora que dadas dos listas del mismo
# tamaño,devuelva la multiplicacion entre los elementos de cada una,
# el primer elemento de la lista 1 por el primero de la lista 2,
# el segundo con el segundo y asi sucesivamente. 
# Sigue la siguiente estructura:

# def prod(l1,l2):
# 	...
# 	except StopIteration:
# 		pass	
# 	return solution

# Añadiendo el bloque except capturamos la excepcion de Stop
# Iteration que se produce al acabar de leer todos
# los elementos de un generador

def fun_generadora_listas(lista_1, lista_2):
    
    if len(lista_1) != len(lista_2):
        raise ValueError("Ambas listas deben tener la misma cantidad de elementos")
    
    try:
        for valor_lista1,valor_lista2 in zip(lista_1,lista_2):
            yield valor_lista1*valor_lista2
        
    except StopIteration:
        pass

# Implementa un generador, que dado un entero n,
# genere n numeros aleatorios.Puedes usarl el metodo
# random de la libreria random para generar numeros aleatorios

import random

def gen_random(numero):
    
    lista_aleatorios = []
    
    for num_aleatorios in range(0,numero):
        numero_aleatorio = round(random.random(),1)
        lista_aleatorios.append(numero_aleatorio)
        
        
    
    yield lista_aleatorios

gen_random(8)

gen_random(8)
        
# Implementa un generador de Fibonacci que genere n numeros de la
# secuencia de Fibonacci que tiene la forma: 0,1,1,2,3,5,8,13,...
# Cutos dos primeros valores son 0 y 1 por definicion y el resto se
# calculan sumando los ultimos valores de la sucesion

def sec_fibonacci(limite):
    
    
    valor_1 = 0
    valor_2 = 1

    for valor in range(limite):
        yield valor_1
        valor_1,valor_2 = valor_2, valor_1 + valor_2
        
        
secu_fibo = sec_fibonacci(8)
print(next(secu_fibo))
print(next(secu_fibo))
print(next(secu_fibo))
print(next(secu_fibo))
print(next(secu_fibo))
print(next(secu_fibo))



# Implementa un generador, que dado un entero n imprima todos los numeros
# inferiores a n multiplicados por 2

def generador_multiplos(entero: int):
    
    nuevo_val = 0
    
    for num in range(1,entero):
        nuevo_val = num * 2
        
    
        yield nuevo_val

a = generador_multiplos(10)
print(next(a))
    
# Implementa un generador, que dado un entero n, genere n numero senares.         

def generar_impares(numero):
    for valor in range(numero*2):
        if valor % 2 != 0:
            yield valor
    
a = generar_impares(10)

#-------------------------------------------------------------------------------------------------------------------------------------------------------
# Crea una funcion que genere una excepcion e imprima su tipo,
# los argumentos de la excepcion y su mensaje de error

def fun_excepcion():
    
    try:
        division = 5/0
    
    except:
        print(f"Se ha producido la excepcion: {ZeroDivisionError}" )
        
a = fun_excepcion()

# Crea una funcion que compute la diferencia entre dos enteros. En caso
# de que la diferencia sea negativa genera una excepcion inventada
# por ti que informe sobre ello. Por ejemplo, la excepcion podria llmarse
# NegativeDifferenceExcepcion

class NegativeDifferenceExcepcion(Exception):
    def __init__(self,mensaje):
        self.mensaje = mensaje
    def __str__(self):
        return self.mensaje
        


def diferencia_enteros(entero_1, entero_2):
    
    try:
        diferencia = entero_1 - entero_2
        if diferencia < 0:
            raise NegativeDifferenceExcepcion("Error: la resta no puede ser negativa") #Aqui tuve que meter el raise ahi porque sino me calculaba la resta y me devolvia el negativo
        return diferencia
        
    except NegativeDifferenceExcepcion as ex: #A esto lo agregue porque sino no me dejaba ejecutar el codigo 
        raise 
    
a = diferencia_enteros(8,7)
b = diferencia_enteros(8,9)
print(a)
print(b) 

# Crea una funcion que calcule la division entre dos numeros. Debe imprimir
# el mensaje "Los parametros deben ser numeros enteros" cuando se genera
# una excepcion de tipo y "El divisor no puede ser 0" cuando se genera un
# zerodivisionerror

def num_division(numero_1,numero_2):
    
    try:
        
        if not isinstance(numero_1,int) or not isinstance(numero_2,int):
            raise TypeError("TypeError:los valores deben ser dos enteros")
        if numero_2 == 0:
            raise ZeroDivisionError("ZeroDivisionError:no se puede dividir por cero")
        division = numero_1 / numero_2    
        return division
    
    except TypeError as e:
        print(e)
    except ZeroDivisionError as e:
        print(e)

num_division(7, 5)
num_division(7.4, 5)
num_division(7, 0)

# Añade a la funcion anterior, un mensaje que se imprima al final de la ejecucion
# de la funcion independientemente de si se ha generado excepcion o no

def num_division(numero_1,numero_2):
    
    try:
        
        if not isinstance(numero_1,int) or not isinstance(numero_2,int):
            raise TypeError("TypeError:los valores deben ser dos enteros")
        if numero_2 == 0:
            raise ZeroDivisionError("ZeroDivisionError:no se puede dividir por cero")
        division = numero_1 / numero_2    
        return division
    
    except TypeError as e:
        print(e)
    except ZeroDivisionError as e:
        print(e)
    finally:
        print("Esto se ejecutara haya o no excepciones")