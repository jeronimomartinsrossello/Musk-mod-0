#Haz un programa que convierta dos listas en un diccionario.
#Input:
#['a', 'b', 'c']
#[1, 2, 3]
#Output: {'a': 1, 'b': 2, 'c': 3}

list_dicc_one = ["a","b","c"]
list_dicc_two = [1,2,3]


dicc_one = {}

for letter in range(0,len(list_dicc_one)):
    dicc_one[list_dicc_one[letter]] = list_dicc_two[letter]
print(dicc_one)

#Haz un programa que fusione dos diccionarios de Python en uno solo.
#Input:
#dict1 = {'diez': 10, 'veinte': 20, 'treinta': 30}
#dict2 = {'treinta': 30, 'cuarenta': 40, 'cincuenta': 50}
#Output: {'diez': 10, 'veinte': 20, 'treinta': 30, 'cuarenta': 40, 'cincuenta': 50}

dict_1 = {'diez': 10, 'veinte': 20, 'treinta': 30}
dict_2 = {'treinta': 30, 'cuarenta': 40, 'cincuenta': 50}

for keys, values in dict_2.items():
    
    dict_1[keys] = values

print(dict_1)

#Haz un programa que imprima el valor de la clave 'history' del siguiente diccionario.
#Input:
#{
#    "class": {
#        "student": {
#            "name": "Mike",
#            "marks": {
#                "physics": 70,
#                "history": 80
#            }
#        }
#    }
#}
#Output: 80
    
dict_class = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}

print(dict_class["class"]["student"]["marks"]["history"])

#Haz un programa que inicialice el diccionario con valores por defecto.
#Input:
#employees = ['Kelly', 'Emma']
#defaults = {"designation": 'Developer', "salary": 8000}
#Output: {'Kelly': {'designation': 'Developer', 'salary': 8000}, 'Emma': {'designation': 'Developer', 'salary': 8000}}

employees = ['Kelly', 'Emma']
defaults = {"designation": 'Developer', "salary": 8000}

dict_employees = dict.fromkeys(employees,defaults)


print(dict_employees)

###Haz un programa que cree un diccionario extrayendo las claves de un diccionario dado.
#Input:
#sample_dict = {
#    "name": "Kelly",
#    "age": 25,
#    "salary": 8000,
#    "city": "New york"}

#keys = ["name", "salary"]
    
#Output: {'name': 'Kelly', 'salary': 8000}

dict_base =  {
    "name": "Kelly",
    "age": 25,
    "salary": 8000,
    "city": "New york"}

keys_db = ["name", "salary"]

dict_done = {}

for keys_db in dict_base:
    dict_done.update({keys_db : dict_base[keys_db]})
    
print(dict_done)

#Haz un programa que elimine una lista de claves de un diccionario.
#Input:
#sample_dict = {
#    "name": "Kelly",
#    "age": 25,
#    "salary": 8000,
#    "city": "New york"
#}
# Keys a eliminar
#keys = ["name", "salary"]
#Output: {'age': 25, 'city': 'New york'}

dict_eliminate = {
    "name": "Kelly",
    "age": 25,
    "salary": 8000,
    "city": "New york"
}

keys = ["name","salary"]
for claves in keys:
    dict_eliminate.pop(claves)
print(dict_eliminate)

#Haz un programa que compruebe si un valor existe en un diccionario.
#Input:
#{'a': 100, 'b': 200, 'c': 300}
#200
#Output: 200 presente en el diccionario

dict_toprove = {'a': 100, 'b': 200, 'c': 300}

value = 200

if value in dict_toprove.values():
    print("{} presente en el diccionario".format(value))

#Haz un programa que cambie el nombre de la clave de un diccionario.
#Input:
#sample_dict = {
#  "name": "Kelly",
#  "age":25,
#  "salary": 8000,
#  "city": "New york"
#}
#Output: {'name': 'Kelly', 'age': 25, 'salary': 8000, 'location': 'New york'}

dict_change_value = {
  "name": "Kelly",
  "age":25,
  "salary": 8000,
  "city": "New york"
}

dict_change_value ["location"] = dict_change_value.pop("city")
print(dict_change_value)

#Haz un programa que obtenga la clave de un valor mínimo del siguiente diccionario.
#Input:
#sample_dict = {
#  'Physics': 82,
#  'Math': 65,
#  'history': 75
#}
#Output: Math

dict_minimum = {
  'Physics': 82,
  'Math': 65,
  'history': 75
}

print(min(dict_minimum, clave = dict_minimum.get))

#Haz un programa que cambie el valor de una clave en un diccionario anidado.
#Input:
#sample_dict = {
#    'emp1': {'name': 'Jhon', 'salary': 7500},
#    'emp2': {'name': 'Emma', 'salary': 8000},
#    'emp3': {'name': 'Brad', 'salary': 500}
#}
#Output:
#{
#   'emp1': {'name': 'Jhon', 'salary': 7500},
#   'emp2': {'name': 'Emma', 'salary': 8000},
#   'emp3': {'name': 'Brad', 'salary': 8500}
#}

dict_change = {
    'emp1': {'name': 'Jhon', 'salary': 7500},
    'emp2': {'name': 'Emma', 'salary': 8000},
    'emp3': {'name': 'Brad', 'salary': 500}
}

dict_change ["emp3"]["salary"] = 500      

print(dict_change)

