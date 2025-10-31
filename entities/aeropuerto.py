import datetime

import pandas as pd

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from entities.slot import Slot


class Aeropuerto:
    def __init__(self, vuelos: pd.DataFrame, slots: int, t_embarque_nat: int, t_embarque_internat: int):
        self.df_vuelos = vuelos
        self.n_slots = slots
        self.slots = {}
        self.tiempo_embarque_nat = t_embarque_nat
        self.tiempo_embarque_internat = t_embarque_internat

        for i in range(1, self.n_slots + 1):
            self.slots[i] = Slot()

        self.df_vuelos['fecha_despegue'] = pd.NaT #sumamos las columnas al dataframe
        self.df_vuelos['slot'] = 0

    def calcula_fecha_despegue(self, row) -> pd.Series: #Calcula la fecha de despegue de un vuelo
        tiempo_embarque = self.tiempo_embarque_nat   #Determina el tiempo de embarque dependiendo del tipo de vuelo
        if row['tipo_vuelo'] == 'INTERNAT':
            tiempo_embarque = self.tiempo_embarque_internat
            
        retraso = 0 #Si hay retraso (es decir, el campo no es '-'), lo convierte a formato datetime y lo transforma a segundos.
        retraso = pd.Timedelta(0)
        if row['retraso'] != '-':
            try:
                retraso_dt = pd.to_datetime(row['retraso'], format='%H:%M', errors='raise')
                retraso = pd.Timedelta(minutes=retraso_dt.minute, seconds=retraso_dt.second)
            except Exception as e:
                print(f"Error al convertir el retraso del vuelo {row['id']}: {row['retraso']}")
                retraso = pd.Timedelta(0)

    # Calcular la fecha de despegue
        row['fecha_despegue'] = row['fecha_llegada'] + pd.Timedelta(minutes=tiempo_embarque) + retraso
        return row
    
    def encuentra_slot(self, fecha_vuelo) -> int:
        for id in self.slots:
            tiempo_espera = self.slots[id].slot_esta_libre_fecha_determinada(fecha_vuelo)
            if tiempo_espera == datetime.timedelta(0):  # ← CORREGIDO: comparación correcta
                return id
        return -1
            

    def asigna_slot(self, vuelo) -> pd.Series:
        slot = -1
        fecha_vuelo = vuelo['fecha_llegada']
    
    # Imprimir fecha inicial del vuelo y slot antes de comenzar la búsqueda
        print(f"Intentando asignar slot al vuelo {vuelo['id']} con fecha de llegada {fecha_vuelo}")

        while slot == -1:  # Intenta asignar con la fecha actual. Si no hay slot libre, reintenta sumando 10 minutos.
            vuelo['fecha_llegada'] = fecha_vuelo
            slot = self.encuentra_slot(vuelo['fecha_llegada'])
        
        # Verificar si encontramos un slot o seguimos buscando
            if slot == -1:
                print(f"No se encontró slot disponible para el vuelo {vuelo['id']} con fecha {fecha_vuelo}. Intentando en 10 minutos.")
        
            fecha_vuelo = fecha_vuelo + datetime.timedelta(minutes=10)
    
    # Imprimir cuando se haya encontrado un slot
        print(f"Se encontró slot {slot} para el vuelo {vuelo['id']} con fecha de llegada {vuelo['fecha_llegada']}")

        vuelo = self.calcula_fecha_despegue(vuelo)
    
    # Imprimir el slot y la fecha de despegue calculada
        print(f"Fecha de despegue calculada para el vuelo {vuelo['id']} es {vuelo['fecha_despegue']}")

        self.slots[slot].asigna_vuelo(vuelo['id'], vuelo['fecha_llegada'], vuelo['fecha_despegue'])

    # Imprimir el mensaje final de asignación
        print(f"El vuelo {vuelo['id']} con fecha de llegada {vuelo['fecha_llegada']} y despegue {vuelo['fecha_despegue']} ha sido asignado al slot {slot}")
    
        vuelo['slot'] = slot
        return vuelo

    
    def asigna_slots(self):
        self.df_vuelos.sort_values(by=['fecha_llegada'], inplace = True) #Ordena los vuelos por fecha de llegada
        while len(self.df_vuelos) > 0: #Toma los primeros n_slots vuelos de la lista (máximo lo que puede procesar a la vez).
            df_vuelo = self.df_vuelos.iloc[0: self.n_slots,:]
            df_vuelo = df_vuelo.apply(lambda vuelo: self.asigna_slot(vuelo), axis=1) #Aplica el método asigna_slot() a cada vuelo del bloque.
            self.df_vuelos = self.df_vuelos.iloc[self.n_slots:,:] #Elimina los vuelos ya procesados del DataFrame original.
        





