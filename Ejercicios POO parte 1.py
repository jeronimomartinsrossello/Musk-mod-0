#Ejercicio 1
#Se ha definido una clase relativa al inventario de un jet imaginario.
#Tambien se ha creado una instancia de esta clase Jet.
#Imprime el primer atributo de la instancia

class Jet:
    def __init__(self,name,country):
        self.name = name
        self.origin = country
        
first_item = Jet("F16","USA")

print(first_item.name)

#Ejercicio 2
#Usando la clase Jet, crea nuevas instancias con los 
#siguientes nombres y origenes

#SU33: Rusia
#AJS37: Sweden
#Mirage2000: France
#F14:USA
#Mig29: URSS
#A10: USA

class Jet:
    def __init__(self,name,country):
        self.name = name
        self.origin = country


SU33_aircraft = Jet("SU33","Rusia")
AJS37_aircraft = Jet("AJS37","Sweden")
Mirage2000_aircraft = Jet("Mirage2000","France")
F14_aircraft = Jet("F14","USA")
Mig29_aircraft = Jet("Mig29","URSS")
A10_aircraft = Jet ("A10","USA")

#Ejercicio 3
#Añade otro atributo llamado "cantidad" a la clase
#El usuario le dara valor pasando un nuevo parametro por el constructor
#A continuacion crear 2 instancias para F14 y Mirage2000 con las cantidades 87 y 35

class Jet:
    def __init__(self,name,country,quantity):
        self.name = name
        self.country = country
        self.quantity = quantity
        
F14_aircraft_renamed = Jet("F14","USA",87)
Mirage2000_aircraft_renamed = Jet("Mirage2000","France",35)

#Ejercicio 4
#Dada la siguiente instancia y sus atributos, crea una clase que la instancie

#np2005 = Nobel ("Peace",2005,"Muhammad Yunus")
#print(np2005.category,np2005.year, np2005.winner)
      
        
class Nobel:
    def __init__(self,category : str ,year : int, winner : str):
        self.category = category
        self.year = year
        self.winner = winner

np2005 = Nobel("Peace",2005,"Muhammad Yunus")
print(np2005.category,np2005.year,np2005.winner)  

#Ejercicio 5
#Crea una clase con el nombre de estudiante, e inicialice atributos como 
#el nombre, la edad y el grado mientras crea un objeto

class Estudiante:
    def __init__(self,nombre : str ,edad : int, grado : str ):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado
        
    def mostrar_estudiante(self):
        print("El alumno {} tiene {} años y cursa en {} grado".format(self.nombre,self.edad,self.grado))
        

Juan = Estudiante("Juan",16, "cuarto")
Juan.mostrar_estudiante()

#Ejercicio 6
#Escribe un programa para crear una clase vacia valida con el nombre de Estudiante,sin propiedades

class Estudiante():
    pass

#Ejercicio 7
#Añade un metodo publico en la clase estudiante que calcule la media de una lista de notas y actualice el valor del atributo grade.
#A continuacion llama a la f(x) en tu programa principal e imprime el valor de grade.

class Estudiante:
    def __init__(self,nombre : str ,edad : int, grado : str):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado
        
    
    
        
    def mostrar_estudiante(self):
        print("El alumno {} tiene {} años y cursa en {} grado".format(self.nombre,self.edad,self.grado,))


    def mean(self,notes):
        self.grade = sum(notes)/len(notes)
        print("El alumno tiene un promedio de {}".format(self.grade))
        
Juan = Estudiante("Juan", 17, " cuarto ")

Juan.mostrar_estudiante()
Juan.mean([7,8,6,7,8])

#Ejercicio 8
#Añade a la clase anterior, un metodo estatico que dada una lista de notas 
#Y sus asignaturas asociadas como diccionario,imprima aquellas asignaturas
#que han recibido una nota inferior a 5.

class Estudiante:
    def __init__(self,nombre : str ,edad : int, grado : str):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado
        
    
    
        
    def mostrar_estudiante(self):
        print("El alumno {} tiene {} años y cursa en {} grado".format(self.nombre,self.edad,self.grado,))


    def mean(self,notes):
        self.grade = sum(notes)/len(notes)
        print("El alumno tiene un promedio de {}".format(self.grade))
    
    @staticmethod
    def average(dictionary):
        for subject,grade  in dictionary.items():
            if grade < 5:
                print(subject)
                
dict_materias = {"matematica" : 5, "literatura" : 4, "historia": 3}
Estudiante.average(dict_materias)

#Ejercicio 9
#Añade un atributo de clase llamado escuela a la clase estudiante y dale un valor predeterminado
#A continuacion, añade un metodo de clase que dado el nombre de otra escuela actualice el valor
#de ese atributo. Llama a tu metodo en el programa principal y asegurate de que funcione

class Estudiante:
    
    #Metodo de clase
    Escuela = "Colegio Sagrado Corazon"
    
    @classmethod
    
    def school_change(cls,new_school):
        cls.Escuela = new_school
    
    def __init__(self,nombre : str ,edad : int, grado : str, grade : list):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado
        
    
    
        
    def mostrar_estudiante(self):
        print("El alumno {} tiene {} años y cursa en {} grado".format(self.nombre,self.edad,self.grado,))


    def mean(self,notes):
        self.grade = sum(notes)/len(notes)
        print("El alumno tiene un promedio de {}".format(self.grade))
    
    @staticmethod
    def average(dictionary):
        for subject,grade  in dictionary.items():
            if grade < 5:
                print(subject)
Juan = Estudiante("Juan", 17, " cuarto ")
Estudiante.school_change("Sagrada familia")
Juan.mean([7,8,9,8,9])
print(Estudiante.Escuela)

#Ejercicio 10
#Añade un metodo privado en la clase anterior,que dado un diccionario
#mes-numero de asistencias,devuelva 1 si algun mes tiene una asistencia <4
#devuelva 2 si algun mes tiene alguna asistencia entre [4,8] o bien devuelva 3 en caso contrario
#Para probar el metodo privado, encapsulalo con una funcion publica que devuelva su resultado.

class Estudiante:
    
    #Metodo de clase
    Escuela = "Colegio Sagrado Corazon"
    
    @classmethod
    
    def school_change(cls,new_school):
        cls.Escuela = new_school
    
    def __init__(self,nombre : str ,edad : int, grado : str):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado
        
    
    
        
    def mostrar_estudiante(self):
        print("El alumno {} tiene {} años y cursa en {} grado".format(self.nombre,self.edad,self.grado,))


    def mean(self,notes):
        self.grade = sum(notes)/len(notes)
        print("El alumno tiene un promedio de {}".format(self.grade))
    
    @staticmethod
    def average(dictionary):
        for subject,grade  in dictionary.items():
            if grade < 5:
                print(subject)

                
               
    def __number_of_assistance(self, assistance):
        lista_asistencias = []
        minimo = 0
        for x in assistance.values():
            lista_asistencias.append(x)
            minimo = min(lista_asistencias)
            
        if minimo < 4:
            return 1
        elif minimo >= 4 and minimo <= 8:
            return 2
        else:
            return 3
    def number_of_assistance(self,assistance):
        return self.__number_of_assistance(assistance)
        
Asistencias = {1 : 10, 
                   2 : 5,
                   3 : 7,
                   4 : 9,
                   5 : 12,
                   6 : 8,
                   7 : 8,
                   8 : 9,
                   9 : 10,
                   10 : 6,
                   11 : 6,
                   12 : 7}
Juan = Estudiante("Juan", 17, " cuarto ")
resultado = Juan.number_of_assistance(Asistencias)
print(resultado)

