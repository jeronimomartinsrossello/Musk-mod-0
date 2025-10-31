import datetime as dt

class Slot:
    def __init__(self):
        self.id = None
        self.fecha_inicial = None
        self.fecha_final = None

    def asigna_vuelo(self, id, fecha_llegada, fecha_despegue): #como los vuelos se inicializan vacios,esto llena sus atributos
        self.id = id
        self.fecha_inicial = fecha_llegada
        self.fecha_final = fecha_despegue

    def slot_esta_libre_fecha_determinada(self, fecha): #nos indica cuantos minutos faltan para que el slot quede libre
        tiempo_espera = dt.timedelta(0)
        if self.fecha_inicial is not None:
            tiempo_espera = max(self.fecha_final - fecha, dt.timedelta(0)) #calcula el tiempo de espera para que el slot se libere 
        
        return tiempo_espera

        
       