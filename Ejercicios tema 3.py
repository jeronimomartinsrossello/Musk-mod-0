#Haz un programa que lea un número decimal por pantalla, lo convierta a entero y lo imprima.
#Input: 4.8    
#Output: 4
var_decimal = float(input("Decimal: ")) 
print(int(var_decimal)) 

#Haz un programa que lea un número decimal por pantalla e imprima su tipo y su valor redondeado en la misma línea.

#Input: 4.8
    
#Output: 
#Introduce un número decimal: 4.8
#Tipo: <class 'float'>, redondeo: 5
    
var_decimal_redondeada = float(input("Decimal: ")) 
print(type(var_decimal_redondeada), "redondeo:" + str(round(var_decimal_redondeada)))

#Haz un programa que lea dos números por pantalla e imprima su diferencia en valor absoluto.
#Input: 14 37
#Output: Diferencia entre 14.0 y 37.0 es 23.0 

var_abs_1 = float(input("Numero 1:"))
var_abs_2 = float(input("Numero 2:"))
diferencia_valor = abs(var_abs_1 - var_abs_2)    
print("Diferencia entre {} y {} es {}".format(var_abs_1,var_abs_2,diferencia_valor))


#agrego una linea solo para hacer una modificacion