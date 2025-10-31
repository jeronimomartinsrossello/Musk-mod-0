#Tema 1

# Escribe una funcion en python para leer el contenido de un archivo de texto "poema.txt"
# linea por linea y mostrar el mismo en pantalla

def leer_archivos(archivo_a_leer):
    try:
        with open (archivo_a_leer,"r") as archivo:
            for linea in archivo:
                print(linea)
                
    except FileNotFoundError:
        print(f"El archivo {archivo_a_leer} no existe")
        
# Escribe una funcion para contar el numero de lineas de un archivo de texto "historia.txt":
# Ejemplo: Si el archivo "story.txt" contiene las siguientes lineas:
# Un niño esta jugando alli.
# Hay un parque infantil.
# Un avion esta en el cielo.
# El cielo es rosa.
# La contraseña puede contener lineas y numeros

# El resultado debe ser 5.

def contar_lineas(archivo_a_leer):
    
    try:
        with open (archivo_a_leer,"r") as archivo:
            lines = len(archivo.readlines())
            print(f"El archivo tiene {lines} lineas")
    
    except FileNotFoundError:
        print(f"El archivo {archivo_a_leer} no existe")
        
        
# Escribe una funcion en Python para contar y mostrar el numero total de palabras en un 
# archivo de texto

def contar_palabras(archivo_a_leer):
    
    try:
        with open (archivo_a_leer,"r") as archivo:
            texto = archivo.read()
            palabras = texto.split()
            return len(palabras)
            print(len(palabras))
    
    except FileNotFoundError:
        print(f"El archivo {archivo_a_leer} no existe")

# Escriba una funcion en Python para leer lineas de un archivo de texto "notas.txt".
# Su funcion debe encontrar y mostrar la aparicion de la palabra "el".

def contar_el(archivo_a_leer):
    counter = 0
    try:
        with open (archivo_a_leer,"r") as archivo:
            texto = archivo.read()
            palabras = texto.split()
            for palabra in palabras:
                if palabra.lower() == "el":
                  counter += 1
            return counter
            print(counter)
            

    except FileNotFoundError:
        print(f"El archivo {archivo_a_leer} no existe")
        
# Escriba una funcion display_words() en python para leer las lineas de un archivo de texto
# "story.txt", y mostrar aquellas palabras que tengan menos de 4 caracteres

def display_words(archivo_a_leer):
    counter = 0
    try:
        with open (archivo_a_leer, "r") as archivo:
            texto = archivo.read()
            palabras = texto.split()
            for palabra in palabras:
                if len(palabra) < 4: 
                    counter += 1

    except FileNotFoundError:
        print(f"El archivo {archivo_a_leer} no existe")


# Un archivo de texto llamado "materia.txt" contiene algun texto, que necesita ser mostrado
# de manera que cada caracter siguiente este separado por un simbolo "#". Escriba una 
# definicion de funcion para hash_display() en Python que muestre todo el contenido del 
# archivo matter.txt en el formato deseado.

# Ejemplo: Si el archivo materia.txt tiene el siguiente contenido almacenado: EL MUDNO ES REDONDO
# La funcion hash_display() deberia mostrar el siguiente contenido: #T#H#E# #W#O#R#L#D# #I#S# #R#O#U#N#D#

def hash_display(archivo_a_leer):
    try:
        with open(archivo_a_leer,"r") as archivo:
            texto = archivo.read()
            palabras_hash = "#" + "#".join(texto) + "#"
            print(palabras_hash)
    
    except FileNotFoundError:
        print(f"El archivo {archivo_a_leer} no existe")
        
# Escribe un programa en Python para generar 26 archivos de texto llamados A.txt, B.txt, y asi
# sucesivamente hasta Z.txt.

import string

def crear_archivos():
    alfabeto = string.ascii_uppercase
    try:
      for archivo in alfabeto:
        with open (archivo + ".txt","x"):
          pass
          print(f"Archivos creados")
    except FileExistsError:
      print(f"Los archivos ya existen")
archivo_a_crear = crear_archivos()

# Escribe un programa en python para añadir texto a un archivo y mostrar el texto en python.txt

def agregar_texto(archivo_a_leer,texto_a_agregar):

    try:
        with open(archivo_a_leer,"a") as archivo:
            archivo.write(texto_a_agregar + "\n")

    except FileNotFoundError:
        print(f"El archivo {archivo_a_leer} no existe")      

archivo = "python.txt"
texto_a_agregar = "Gano Colon :)"

agregar_texto(archivo,texto_a_agregar)

with open(archivo, "r")as archivo:
    texto_1 = archivo.read()
print (texto_1)

#Escribe un programa en python para calcular la frecuencia de todas
#las palabras de un archivo txt.

from collections import Counter

def contar_palabras(archivo_a_leer):
    try:
        with open (archivo_a_leer,"r") as archivo:
            texto = archivo.read()
            palabras = texto.split()
            frecuencia = Counter(palabras)
            return frecuencia

    except FileNotFoundError:
        print(f"El archivo {archivo_a_leer} no existe")
mi_texto = contar_palabras("texto.txt")
print(mi_texto)

#Escribe un programa en python para comprobar si un archivo especificado existe.

import os

def archivo_existe(archivo_a_leer):
  archivo = os.path.exists(archivo_a_leer)
  if archivo:
    print(f"El archivo {archivo_a_leer} existe")
  else:
    print(f"El archivo {archivo_a_leer} no existe")

file = archivo_existe("texto.txt")

#----------------------------------------------------------------------------------------------------------------------------

#Tema 2:

# Para realizar los ejercicios usar el archivo csv Automobile_data.csv.
# A partir del conjunto de datos dado,imprime las cinco primeras y ultimas filas.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("Modulo5_Automobile_data-221102-123259.csv")

df = pd.head()

df = pd.tail()

# Limpia el conjunto de datos y actualiza el archivo CSV. Reemplaza todos los valores
# de las columnas que contengan ?, n.a, o NaN.

df = pd.read_csv("Modulo5_Automobile_data-221102-123259.csv")

df.shape()

df.info()

df.head()

df.tail()

car_df = pd.concat([df, df]).copy() #verifico si hay duplicados

car_df.shape

car_df.drop_duplicates(inplace=True) #verifico que en este caso no hay duplicados

car_df.shape

car_df.columns

car_df.drop(columns= ["Unnamed: 0"], axis=1, inplace=True) #elimino la columna Unnamed 0 ya que no me aporta nada util

car_df.columns

car_df.rename(columns = {"index" : "car"},inplace = True)
car_df.set_index("car")

car_df.replace(to_replace=['?', 'n.a',"NaN"], value=np.nan, inplace=True)

#----------------------------------------------------------------------------------------------------------------------------------

# Encuentra el nombre de la empresa del coche mas caro.Imprime el nombre de la empresa del coche
# mas caro y su precio.

auto_mas_caro = car_df.loc[car_df['price'].idxmax()]
print(f"Compañia:{auto_mas_caro['company']}, Precio: {auto_mas_caro['price']}")

#Imprime todos los datos de los coches Toyota.

toyota = car_df.loc[car_df["company"] == "toyota"]
print(toyota)

#Cuenta el total de coches por empresa

car_company = car_df["company"].value_counts()
print(car_company)

#Encuentra el coche con el mas alto de precio de cada empresa

autos_mas_costosos = car_df.groupby("company")["price"].max()
print(autos_mas_costosos)

#Encuentra el kilometraje medio de cada de empresa fabricante de automoviles

kilometraje_medio = car_df.groupby(("company"))["average-mileage"].mean()
print(kilometraje_medio)

#Ordena todos los coches por la columna Precio.

ordenados_por_precio = car_df.sort_values(by="price", ascending=False)
print(ordenados_por_precio)

#Concatena dos dataframes utilizando las siguientes condiciones:
#GermanCars= {"Company":["Ford","Mercedes","BMW","Audi"],"Price":[23845,171995,135925,71400]}
#japaneseCars = {"Company":["Toyota","Honda","Nissan","Mitsubishi"], "Price":[29995,23600,61500,58900]}


df_german = pd.DataFrame.from_dict({"Company":["Ford","Mercedes","BMW","Audi"],"Price":[23845,171995,135925,71400]})
df_japanese = pd.DataFrame.from_dict({"Company":["Toyota","Honda","Nissan","Mitsubishi"], "Price":[29995,23600,61500,58900]})

df_german_japanese = pd.concat([df_german, df_japanese], axis= 0)
df_german_japanese.reset_index(drop=True, inplace=True)
print(df_german_japanese)

#Combina dos DataFrame utilizando la siguiente condicion.Crea dos dataframe utilizando los siguientes dos Dicts,
#fusionalos y añade el segundo dataframe como una nueva columna al primer dataframe
# Car_Price = {"Company": ["Toyota","Honda","BMW","Audi"],"Price": [23845,17995,135925,71400]}
# Car_Horsepower = {"Company": ["Toyota","Honda","BMW","Audi"],"horsepower":[141,80,182,160]}

precio_coche = pd.DataFrame.from_dict({"Company": ["Toyota","Honda","BMW","Audi"],"Price": [23845,17995,135925,71400]})
potencia_coche = pd.DataFrame.from_dict({"Company": ["Toyota","Honda","BMW","Audi"],"horsepower":[141,80,182,160]})

df_precio_potencia = pd.merge(precio_coche,potencia_coche, on = "Company")
print(df_precio_potencia)

#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------
#TEMA 3:

#Crea un array de enteros 4X2 e imprime sus atributos. Nota: El elemento debe ser de tipo
#unsignedint16.Imprime los siguientes atributos:
#La shape del array
#Las dimensiones del array
#El tamaño de cada elemento del array en bytes.

mi_array = np.array(([1,2],[3,4],[5,6],[7,8]), dtype= np.uint16)
print(np.shape(mi_array))
print(np.ndim(mi_array))
print(mi_array)

#Crea una matriz de enternos 5X2 de un rango entre 100 y 200 tal que la diferencia 
#entre cada elemento sea 10

mi_array_5x2 = np.array(np.arange(100,200,10).reshape(5,2))
print(mi_array_5x2)

#A continuacion se muestra el array Numpy proporcionado. Devuelve un array de elementos tomando
#la tercera columna de todas las filas

#sampleArray = numpy.array([11,22,33],[44,55,66],[77,88,99])

sampleArray = np.array(([11,22,33],[44,55,66],[77,88,99]))
array_3_columna = sampleArray[:,2]
print(array_3_columna)

#Devuelve un array de filas impares y columnas pares dado el siguiente array:
#sampleArray = np.array([[3,6,9,12],[15,18,21,24],[27,30,33,36],[39,42,45,48],[51,54,57,60]])

sampleArray_1 = np.array([[3,6,9,12],[15,18,21,24],[27,30,33,36],[39,42,45,48],[51,54,57,60]])
parray_impar_par = sampleArray_1[::1,2::1]
print(parray_impar_par)

#Crea una matriz de resultados sumando las siguientes dos matrices de NumPy.A continuacion
#modifica la matriz de resultados calculando el cuadrado de cada elemento

#arrayOne = np.array([[5,6,9],[21,18,27]])
#arrayTwo = np.array([[15,33,24],[4,7,1]])

arrayOne = np.array([[5,6,9],[21,18,27]])
arrayTwo = np.array([[15,33,24],[4,7,1]])

matriz_suma = arrayOne + arrayTwo
print(matriz_suma)

matriz_cuadrado = matriz_suma ** 2
print(matriz_cuadrado)

#Divide la matriz en cuatro submatrices de igual tamaño.Nota: Crea una matriz de enteros 8x3
#de un rango entre 10 y 34 de tal manera que la diferencia entre cada elemento sea 1 y luego
#divide la matriz en cuatro submatrices de igual tamaño

matriz_10_34 = np.arange(10,34,1).reshape(8,3)
print(matriz_10_34)

submatriz_1 = matriz_10_34[1:4,0:2]
submatriz_2 = matriz_10_34[2:5,1:3]
submatriz_3 = matriz_10_34[3:6,1:4]
submatriz_4 = matriz_10_34[5:8,0:2]

print ("Submatriz_1:\n",submatriz_1)
print ("Submatriz_2\n",submatriz_2)
print ("Submatriz_3:\n",submatriz_3)
print ("Submatriz_4:\n",submatriz_4)

#Ordena el siguiente array de NumPy:
#Caso 1:Ordenar el array por la segunda fila
#Caso 2:Ordenar el array por la segunda columna

#sampleArray = np.array([[34,43,73],[82,22,12],[53,9,66]])

sampleArray = np.array([[34,43,73],[82,22,12],[53,9,66]])


array_ordenado_fila = sampleArray[sampleArray[:,2].argsort()]
print(array_ordenado_fila)

array_ordenado_columna = sampleArray[:,sampleArray[2,:].argsort()]
print(array_ordenado_columna)

#Imprime el maximo del eje 0 y el minimo del eje 1 de la siguiente matriz bidimensional:
#sampleArray = np.array([[34,43,73],[82,22,12],[53,94,66]])

sampleArray = np.array([[34,43,73],[82,22,12],[53,94,66]])

max_eje_0 = np.max(sampleArray,axis=1)
print(max_eje_0)
min_eje_1 = np.min(sampleArray,axis=0)
print(min_eje_1)

#Elimina la segunda columna de una matriz dada e inserta la siguiente columna nueva en su lugar

#sampleArray = np.array([[34,43,73],[82,22,12],[53,94,66]])
#newColumn = np.array([[10,10,10]])

sampleArray = np.array([[34,43,73],[82,22,12],[53,94,66]])
newColumn = np.array([[10,10,10]])

sampleArray[:,1] = newColumn
print(sampleArray)


#----------------------------------------------------------------------------------------------------------------------------------------------------------------

#TEMA 4:

#Para resolver estos ejercicios debes usar el fichero csvcompany_sales_data.csv.
#Lee el beneficio total de todos los meses y muestralo mediante un
#grafico de lineas.Se proporcionan los datos del beneficio total de cada mes.
#El grafico de lineas generado debe incluir las siguientes propiedades:
#Nombre de la etiqueta X = Numero de mes
#Nombre de la etiqueta Y = Beneficio total

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("/content/Modulo5_company_sales_data-221102-123259.csv")

df.head(13)

df.set_index("month_number",inplace = True)

df.shape


profit = df["total_profit"]

plt.xlabel("Numero de mes")
plt.ylabel("Beneficio total")
plt.xticks(range(0,13))
plt.ylim(150000,500000)
plt.title("Beneficio por mes")
plt.plot(profit)

plt.show()

#Obtenga el beneficio de todos los meses y muestre un grafico de lineas con las 
#siguientes propiedades de estilo:
#Estilo de linea punteada y el color de la linea debe ser rojo
#Mostrar la leyenda en la parte inferior derecha
#Nombre de la etiqueta X=Numero de mes
#Nombre de etiqueta Y = Beneficio total
#Añadir un marcador de circulo.
#El ancho de la linea debe ser 3

profit = df["total_profit"]

plt.xlabel("Numero de mes")
plt.ylabel("Beneficio total")
plt.ylim(150000,500000)
plt.xticks(range(0,13))
plt.title("Beneficio por mes")
plt.plot(profit, label = "Profit data of last year", color = "red",marker = 'o',linestyle='--',linewidth = 3, markerfacecolor = 'black')
plt.legend(loc='lower right')
plt.show()

#Lee todos los datos de ventas de productos y mostrarlos mediante un grafico multilinea.
#Muestra el numero de unidades vendidas por mes para cada producto utilizando graficos
#multilinea.(es decir,una linea de trazado separada para cada producto)

crema_cara = df["facecream"]
limpia_cara = df["facewash"]
pasta_dientes = df["toothpaste"]
jabon_baño = df["bathingsoap"]
champu = df["shampoo"]


plt.xlabel("Numero mes")
plt.ylabel("Unidad de ventas en numero")
plt.xticks(range(0,13))
plt.ylim(1000,18000)
plt.xlim(0,13)
plt.title("Ventas")

plt.plot(crema_cara,label = "ventas crema cara", marker = 'o',color = 'blue',linestyle = '-')
plt.plot(limpia_cara,label = "ventas limpia cara", marker = 'o',color = 'brown',linestyle = '-')
plt.plot(pasta_dientes,label = "ventas pasta", marker = 'o',color = 'yellow',linestyle = '-')
plt.plot(jabon_baño,label = "ventas jabon", marker = 'o',color = 'green',linestyle = '-')
plt.plot(champu,label = "ventas champu", marker = 'o',color = 'black',linestyle = '-')


plt.legend(loc='upper left')
plt.show()

#Lee los datos de las ventas de pasta de dientes de cada mes y muestralos mediante un grafico de 
#dispersion(scatter). Ademas, añade una cuadricula en el grafico. El estilo de la cuadricula debe ser "-"

pasta_dientes = df["toothpaste"]


plt.xlabel("Numero de mes")
plt.ylabel("Numero de unidades vendidas")
plt.xlim(0,13)
plt.ylim(4000,9000)
plt.xticks(range(0,13))
plt.title("Ventas de pasta de dientes")

plt.scatter(range(1,13),pasta_dientes,marker = 'o',color = 'blue',label = "Venta de pasta de dientes")
plt.legend(loc='upper left')
plt.grid(linestyle = "--")

plt.show()

#Lee los datos de ventas de los productos crema facial y lavado de cara y muestralos mediante el
#grafico de barras.El grafico de barras debe mostrar el numero de unidades vendidas por mes para 
#cada producto. Añade de una barra distina para cada producto en el mismo grafico

crema_cara = df["facecream"]
limpia_cara = df["facewash"]

width = 0.2
plt.xlabel("Número de mes")
plt.ylabel("Unidades de ventas en número")
plt.title("Facewash and Facecream Sales Data")
plt.xticks(range(1,13))
plt.xlim(0, 13)
plt.ylim(0, 4500)


plt.bar([x - width/2 for x in range(1,len(crema_cara)+ 1)], crema_cara, label="Ventas crema facial", color="blue", width=width, align='center')
plt.bar([x + width/2 for x in range(1,len(limpia_cara)+1)], limpia_cara, label="Ventas lavado de cara", color="orange", width=width, align='center')

plt.grid(linestyle="--")

plt.legend(loc='upper left')

plt.show()

#Lee los datos de ventas de jabon de baño de todos los meses y muestralos mediante un grafico de barras.
#Guarda este grafico en tu disco duro.

jabon_baño = df["bathingsoap"]

plt.xlabel("Numero de mes")
plt.ylabel("Numero de unidades vendidas")
plt.xlim(0,13)
plt.ylim(0,15000)
plt.xticks(range(0,13))
plt.title("Ventas de jabon de baño")

plt.bar(range(1,len(jabon_baño)+1),jabon_baño, color = "blue", width = 0.6)
plt.grid(linestyle = "--")

plt.show()

plt.savefig("ventas_jabon_baño.png")

#Lee el beneficio total de cada mes y muestralo utilizando el histograma para ver los rangos 
#de beneficio mas comunes

profit = df["total_profit"]

plt.xlabel("Beneficios")
plt.ylabel("Frecuencia")
plt.xlim(10000,500000)
plt.ylim(0,8)
plt.title("Distribucion de beneficios")


plt.hist(profit,label = "profit", bins= 5, color = 'blue', edgecolor = 'black')
plt.legend(loc='upper left')
plt.show()

#Calcula los datos de ventas totales del ultimo año para cada producto y muestralos mediante
#un grafico circular.Nota:En el grafico circular muestra el numero de unidades vendidas por
#año para cada producto en porcentaje

sumatoria_total_profit = df["total_profit"].sum()
sumatoria_facecream = df["facecream"].sum()/sumatoria_total_profit *100
sumatoria_facewash = df["facewash"].sum()/sumatoria_total_profit *100
sumatoria_toothpaste = df["toothpaste"].sum()/sumatoria_total_profit *100
sumatoria_bathingsoap = df["bathingsoap"].sum()/sumatoria_total_profit *100
sumatoria_shampoo = df["shampoo"].sum()/sumatoria_total_profit *100
sumatoria_hidratante = df["moisturizer"].sum()/sumatoria_total_profit *100

nombres = ["facecream","facewash","toothpaste","bathingsoap","shampoo","hidratante"]

porcentajes = [sumatoria_facecream,sumatoria_facewash,sumatoria_toothpaste,sumatoria_bathingsoap,sumatoria_shampoo,sumatoria_hidratante]


plt.title("Sales")

plt.pie([sumatoria_facecream,sumatoria_facewash,sumatoria_toothpaste,sumatoria_bathingsoap,sumatoria_shampoo,sumatoria_hidratante] ,labels = nombres,autopct = "%1.2f%%")
plt.legend(nombres, loc="lower right")
plt.show()

#Lee el jabon de baño de todos los meses y visualizalo utilizando el Subplot

jabon_baño = df["bathingsoap"]
limpia_cara = df["facewash"]

fig, (sub_plt1, sub_plt2) = plt.subplots(2, 1, sharex=True)


sub_plt1.plot(jabon_baño,label = "Unidades de venta", color = "black",marker = 'o',linestyle = '-')
sub_plt1.set_title('Ventas jabon de baño')
plt.xlim(-1,13)
plt.ylim(0,15000)
plt.xticks(range(0,13))


sub_plt2.plot(limpia_cara,label = "Unidades de venta", color = "red",marker = 'o',linestyle = '-')
sub_plt2.set_title('Ventas limpieza de cara')
plt.xlim(-1,13)
plt.ylim(0,15000)
plt.xticks(range(0,13))

plt.show()

#Lee todos los datos de las ventas de productos y muestralos mediante el diagrama de pila

plt.figure(figsize=(10, 6))  


plt.stackplot(df["month_number"],df["facecream"], df["facewash"], df["toothpaste"],
              df["bathingsoap"], df["shampoo"], df["moisturizer"],
              labels=['Crema facial', 'Lavado de cara', 'Pasta de dientes',
                      'Gel de baño', 'Shampoo', 'Moisturizer'])

plt.xlabel('Numero del mes')
plt.ylabel('Unidades de ventas en numero')
plt.title('Todas las ventas de productos en un stack plot')


plt.legend(loc='upper left')

plt.show()
















,


