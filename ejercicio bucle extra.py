# 📌 Apartado 1 - "Cuenta regresiva para el despegue" (Nivel
# fácil)
# 📜 Tarea:
# 1. Realizar una cuenta regresiva desde un número inicial hasta 1.
# 2. Al llegar a 1, mostrar "🔥 🚀 ¡Despegue exitoso! ".


valor_inicial = 10


while valor_inicial > 1:
    for valor in range(valor_inicial,0,-1):
        print(valor)
    
    print("🔥 🚀 ¡Despegue exitoso!")
    break

# 📌
#  Apartado 2 - "Aterrizaje en Marte con corrección de 
# trayectoria" (Nivel intermedio)
#  📜Tarea:
#  1. El astronauta introduce la velocidad de descenso.
#  2. Si la velocidad es mayor de 10 m/s, el sistema muestra "
#  ¡Peligro! Reduzca la velocidad." y le pide reducirla.
#   
# 3. Si la velocidad es segura (≤10 m/s), el aterrizaje comienza y se reduce gradualmente hasta 
# 0.
#  4. Cuando la velocidad llega a 0, se muestra " "Aterrizaje exitoso en Marte"


velocidad_descenso = int(input("Introduce la velocidad de descenso: "))

while velocidad_descenso > 10:
    print("¡Peligro! Reduzca la velocidad.")
    velocidad_descenso = int(input("Introduce una nueva velocidad de descenso"))
    
print("Aterrizaje en Marte comenzando")

while velocidad_descenso > 0:
    print(f"La velocidad de descenso es: {velocidad_descenso} m/s")
    velocidad_descenso -= 1
    
print("Aterrizaje exitoso en Marte")

# Apartado 3 - "Misión de exploración con tiempo limitado"
#  (Nivel avanzado)
#  📜Tarea:
#  1. El astronauta tiene un tiempo máximo de 10 horas para explorar Marte.
#  2. En cada hora, el astronauta decide entre tres actividades:
#  • Buscar recursos (toma 2 horas)
#  • Analizar el suelo (toma 3 horas)
#  • Explorar el entorno (toma 1 hora)
#  3. Si el tiempo se agota, el sistema muestra " 
 
 
#  ⏳
#  Tiempo agotado. Regresando a la nave...



sumatoria_tiempo = 10
print(f"Tiempo disponible {sumatoria_tiempo} horas")

while sumatoria_tiempo > 0:
    print("Que actividad desearia realizar?\n")
    print("Explorar el entorno (toma 1 hora)")
    print("Buscar recursos (toma 2 horas)")
    print("Analizar el suelo (toma 3 horas)")
    
    actividad = int(input("Introduce el numero de la actividad a realizar:"))
    
    if actividad == 1 and sumatoria_tiempo >=1:
        sumatoria_tiempo -= 1
    elif actividad == 2 and sumatoria_tiempo >=2:
        sumatoria_tiempo -=2
    elif actividad == 3 and sumatoria_tiempo >=1:
        sumatoria_tiempo -= 3
    elif actividad != 1 or 2 or 3:
        print("Tienes que introducir un numero valido")
    else: 
        print("No queda mas tiempo disponible")
    
    print(f"Tiempo disponible {sumatoria_tiempo} horas")
    
print("Tiempo agotado, regresa a la nave")        


#  Apartado 4 - "Reparaciones críticas en la nave" (Nivel 
# experto)
#  ".
#  📜Tarea:
# 1. Antes de regresar a la Tierra, la nave tiene 3 fallos críticos que deben repararse.
#  2. Cada fallo requiere una secuencia exacta de 4 pasos (por ejemplo, ajustar, soldar, reiniciar, 
# comprobar).
#  3. Si el astronauta falla un paso, debe reiniciar toda la secuencia desde el principio.
#  4. Al completar todas las reparaciones, la nave puede despegar.


def fallo_funcion(secuencia_correcta):
    lista_secuencia = []
    
    for valor in range(len(secuencia_correcta)):                 # diccionario con la secuencia correcta
        reparacion = input("Introduce el siguiente paso de la reparacion: ")
        lista_secuencia.append(reparacion)  #creo una lista con las respuestas
    
    if lista_secuencia != secuencia_correcta[:valor + 1]:  #vuelva a cero si el usuario se equivoca 
        print("Secuencia Incorrecta. Intentar nuevamente")
        return False
    else:
        print("Reparacion completada")
        return True 
        
def reparar_nave(fallos):  #funcion para intentar la reparacion.
    for fallo,secuencia in fallos.items(): 
        print(f"Reparando fallo {fallo}")
        while not fallo_funcion(secuencia): 
            pass 
    
    print("Todas las reparaciones completadas")

dict_errores = {"Motor" : ["ajustar","soldar","reiniciar","comprobar"],
                "Chasis" : ["soldar","ajustar","reiniciar","comprobar"],
                "Software": ["programar","ajustar","reiniciar","comprobar"]}

reparar_nave(dict_errores)

#  EJERCICIOS EXTRA (NO ES OBLIGATORIO)
#  🚀
#  Desafío Extremo: "Escape de la Tormenta Solar"
#  Objetivo:
#  📌
#  El astronauta está en una base en Marte y debe regresar a la nave antes de que una tormenta solar 
# lo alcance.
#  📜
#  Reglas:
#  1. La tormenta avanza a una velocidad aleatoria entre 1 y 5 km por turno.
#  2. El astronauta está a 50 km de la nave y debe caminar hacia ella.
#  3. En cada turno, el astronauta decide cuánta distancia avanzar (entre 1 y 6 km).
#  4. Si la tormenta alcanza o supera su posición, pierde.
#  5. Si llega a la nave antes de ser alcanzado, gana.
#  🛠
#  ️
#  Mecánica del Juego:
#  • Turnos: Cada turno, el astronauta elige cuántos km moverse.
#  • Tormenta: La tormenta avanza una distancia aleatoria.
#  • Condiciones de victoria/derrota:
#  • Si la posición del astronauta ≥ 50 km, gana.
#  • Si la tormenta alcanza su posición, pierde

import random

def juego_astronauta():

    distancia_astronauta = 50
    distancia_tormenta = 0
    turno = 1
    
    while True:
        avance_astronauta = int(input(f"Turno {turno} del astronauta "))
        if avance_astronauta < 1 or avance_astronauta > 6:
            print("Inserta un valor entre 1 y 6")
            continue
        
        distancia_astronauta -= avance_astronauta
        
        avance_tormenta = random.randint(1,5)
        distancia_tormenta += avance_tormenta
        
        print(f"La tormenta avanza {avance_tormenta} km")
        print(f"Distancia a la nave:{distancia_astronauta} km")
        print(f"Distancia de la tormenta {distancia_tormenta} km")
        
        if distancia_astronauta <= 0:
            print("Felicitaciones! Has ganado")
            break
        elif distancia_tormenta >= 50 - distancia_astronauta:
            print("La tormenta ha llegado antes,has perdido :(.")
            break
        
        turno += 1
























