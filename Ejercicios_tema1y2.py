#Haz un programa que escriba una línea con el mensaje “Buenos días a todo el mundo!”.






#Input: print("Buenos dias a todo el mundo!")
    
#Output: Buenos dias a todo el mundo!

print("Buenos dias a todo el mundo!")

#Haz un programa que declare tres palabras a, b y c, y que escriba una línea con c, b y a en este orden.
#Input: 'hola' 'adios' 'hasta pronto'
    
#Output: hasta pronto adios hola

a = "hola"
b = "adios"
c = "hasta pronto"
print(c,b,a)

#Haz un programa que declare dos números y que escriba la suma.

#Input: 10 20 
    
#Output: 30

x = 10
y = 20
print(x*y)

#Haz un programa que declare dos números y que escriba el máximo.

#Input: 10 20 
    
#Output: 20

print(max(10,20))

#Haz un programa que declare tres números, todos diferentes, y que escriba el máximo.
#Input: 10 20 30
    
#Output: 30

z = 30
print(max(x,y,z))

#Hacer un programa que dado un valor calcule su cuadrado y el cubo.


#Input: 10
    
#Output: 100 1000

print(x**2) #se pueden hacer de dos maneras, con ** o bien con la funcion pow
print(x**3)
print(pow(x,2))
print(pow(x,3))

#Haz un programa que devuelva el valor absoluto de un número.


#Input: -10
    
#Output: 10

print(abs(-x))

#Haz un programa que lea dos naturales a y b, con b > 0, y que escriba la división entera d y el residuo r de a entre b.
# Recordad que, por definición, d y r tienen que ser los únicos enteros tales que 0 ≤ r < b y d · b + r = a. Ejemplo: a=32, b=5, d=6, r=2 ya que 32 = 5 * 6 + 2

#Input: 32 5
    
#Output: dividendo: 32, divisor: 5, residuo: 2, cuociente: 6
    
a = 64
b = 7
d= a//b
r = a%b

print("dividendo:" + str(a),"divisor:"+str(b),"residuo:"+str(r),"cociente:"+str(d))

#Haz un programa que, dada una cantidad de segundos, diga cuántas horas, minutos y segundos representa.
#Input: 3600
#Output: 3600 segundos son 60.0 minutos y 1.0 horas

segundos = 3600
horas = float(segundos/60)
minutos = float(segundos/3600)
print("{} segundos son {} minutos y {} horas".format(segundos,horas,minutos)) 


#Haz un programa que dada una temperatura en grados Celsius la muestre en grados Fahrenheit y en grados Kelvin. (F= 1.8C + 32 y ºK =°C + 273ºK).
#Input: 40
#Output:

#Temperatura en Celsius: 40
#Temperatura en Fahrenheit: 104.0
#Temperatura en Kelvin: 313

Celsius = 40
Farenheit = Celsius *1.8 + 32
Kelvin = Celsius + 273

print("#Temperatura en Celsius: " + str(Celsius))
print("#Temperatura en Farenheit: " + str(Farenheit))
print("#Temperatura en Kelvin: "+ str (Kelvin))

