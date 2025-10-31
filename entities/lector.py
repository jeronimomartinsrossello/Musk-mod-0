import abc
import os
import pandas as pd
import numpy
import csv
import json


class Lector:
    def __init__(self, path: str):
        self.path = path

    def _comprueba_extension(self, file_extension): #divide la extension para comprobar que sea correcta
        extension = os.path.splitext(self.path)[1]
        if file_extension != extension:
            raise Exception("El archivo no tiene la extension correspondiente")
        else:
            return True    

    def lee_archivo(self):
        raise NotImplementedError("Las subclases deben implementar el metodo")

    @staticmethod #COnvierte los diccionarios de las clases Lectortext y LectorJson 
    def convierte_dict_a_csv(data: dict):
        df = pd.DataFrame.from_dict(data,orient ="index")
        return df


class LectorCSV(Lector):
    def __init__(self, path: str):
        super().__init__(path)

    def lee_archivo(self, datetime_columns=[]):
        df = None

        try:
            with open(self.path,'r') as file:
                if super()._comprueba_extension(".csv"):
                    df = pd.read_csv(self.path)
                    for column in datetime_columns: #convierte la columna al tipo datetime
                        if column in df:
                            df[column] = pd.to_datetime(df[column])
                        else:
                            raise Exception("La columna no existe")
                        
        except FileNotFoundError:
            print("El archivo no existe")
        
        return df
        
class LectorJSON(Lector):
    def __init__(self, path: str):
        super().__init__(path)

    def lee_archivo(self):
                
            if super()._comprueba_extension(".json"):               
                with open(self.path,'r') as file:
                
                    data = json.load(file)
            
            return data
        
    def convierte_dict_a_csv(self, data):
        # Si 'data' es una lista, podemos crear el DataFrame directamente
        df = pd.DataFrame(data)
        return df

class LectorTXT:
    def __init__(self, path):
        self.path = path

    def lee_archivo(self):
        with open(self.path, 'r', encoding='utf-8') as file:
            lineas = file.readlines()
        return lineas

    def convierte_dict_a_csv(self, lineas):
        # Suponiendo que la primera línea es el header
        columnas = lineas[0].strip().split(',')
        data = [linea.strip().split(',') for linea in lineas[1:]]
        return pd.DataFrame(data, columns=columnas)



