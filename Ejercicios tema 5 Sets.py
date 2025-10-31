#Haz un programa que añada una lista de elementos a un conjunto.
#Input:
#{"Yellow", "Orange", "Black"}
#["Blue", "Green", "Red"]
#Output: {'Black', 'Blue', 'Yellow', 'Green', 'Red', 'Orange'}

set_1 = {"Yellow", "Orange", "Black"}
list_one_set = ["Blue", "Green", "Red"]

set_1.update(list_one_set)

print(set_1)

#Haz un programa que devuelva un nuevo conjunto de elementos idénticos de dos conjuntos.
#Input:
#set1 = {10, 20, 30, 40, 50}
#set2 = {30, 40, 50, 60, 70}
#Output: {40, 50, 30}

set_one = {10, 20, 30, 40, 50}
set_two = {30, 40, 50, 60, 70}

set_intersected = set_one.intersection(set_two)

print(set_intersected)

#Haz un programa que obtenga sólo elementos únicos de dos conjuntos.
#Input:
#set1 = {10, 20, 30, 40, 50}
#set2 = {30, 40, 50, 60, 70}   
# Output: {70, 40, 10, 50, 20, 60, 30}

set_one = {10, 20, 30, 40, 50}
set_two = {30, 40, 50, 60, 70}

set_one.union(set_two)

print(set_one)

#Haz un programa que actualice el primer conjunto con elementos que no existen en el segundo conjunto.
#Input:
#set1 = {10, 20, 30}
#set2 = {20, 40, 50}   
#Output: set1 {10, 30}

set_act_1 = {10, 20, 30}
set_act_2 = {20, 40, 50} 

set_act_1.difference_update(set_act_2)

print(set_act_1)

#Haz un programa que elimine elementos del conjunto a la vez.
#Input: set1 = {10, 20, 30, 40, 50}
#Output: {40, 50}

set_difference = {10, 20, 30, 40, 50}
set_difference.difference_update({10,20,30})

print(set_difference)

#Haz un programa que devuelva un conjunto de elementos presentes en el conjunto A o B, pero no en ambos.
#Input: 
#set1 = {10, 20, 30, 40, 50}
#set2 = {30, 40, 50, 60, 70}
#Output: {20, 70, 10, 60}

set_A = {10, 20, 30, 40, 50}
set_B = {30, 40, 50, 60, 70}

set_A.symmetric_difference_update(set_B)

print(set_A)

#Haz un programa que compruebe si dos conjuntos tienen algún elemento en común. En caso afirmativo, mostrar los elementos comunes.
#Input:
#set1 = {10, 20, 30, 40, 50}
#set2 = {60, 70, 80, 90, 10}
#Output: Tienen en común {10}
 
set_first = {10, 20, 30, 40, 50}
set_second = {60, 70, 80, 90, 10}

if set_first.isdisjoint(set_second):
    print("No tienen valores en comun")

else:
    print("Tienen valores en comun {}".format(set_first.intersection(set_second)))
    
#Haz un programa que actualice el conjunto1 añadiendo elementos del conjunto2, excepto los elementos comunes.
#Input:
#set1 = {10, 20, 30, 40, 50}
#set2 = {30, 40, 50, 60, 70}    
#Output: {70, 10, 20, 60}

set_conj_1 = {10, 20, 30, 40, 50}
set_conj_2 = {30, 40, 50, 60, 70}

set_conj_1.symmetric_difference_update(set_conj_2)
print(set_conj_1)

#Haz un programa que actualice el conjunto1 añadiendo elementos del conjunto2, excepto los elementos comunes.
#Input:
#set1 = {10, 20, 30, 40, 50}
#set2 = {30, 40, 50, 60, 70}
#Output: {40, 50, 30}

set_last = {10, 20, 30, 40, 50}
set_last_2 = {30, 40, 50, 60, 70}

set_last.intersection_update(set_last_2)
print(set_last) 