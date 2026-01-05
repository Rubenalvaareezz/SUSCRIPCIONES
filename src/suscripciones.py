from collections import defaultdict
import csv
from datetime import date, datetime
from typing import NamedTuple
Suscripcion = NamedTuple("Suscripcion",
            [("nombre", str),
            ("dni", str),
            ("fecha_inicio", date),
            ("fecha_fin", date | None), # Será None si la suscripción sigue activa
            ("tipo_plan", str),
            ("num_perfiles", int),
            ("precio_mensual", float),
            ("addons", list[str])
            ])

def lee_suscripciones(ruta_fichero: str) -> list[Suscripcion]:
    with open(ruta_fichero, encoding="utf-8") as f:
        lector = csv.reader(f)
        next(lector)
        lista_final=[]
        for nombre,dni,fecha_inicio,fecha_fin,tipo_plan,num_perfiles,precio_mensual,addons in lector:
            fecha_inicio = datetime.strptime(fecha_inicio, "%Y-%m-%d").date()
            fecha_fin = parsea_fecha(fecha_fin)
            num_perfiles = int(num_perfiles)
            precio_mensual = float(precio_mensual)
            addons = parsea_addons(addons)
            tupla = Suscripcion(nombre,dni,fecha_inicio,fecha_fin,tipo_plan,num_perfiles,precio_mensual,addons)
            lista_final.append(tupla)
    return lista_final


def parsea_fecha(fecha:str)->date|None:
    if fecha:
        fecha = datetime.strptime(fecha, "%Y-%m-%d").date()
    else:
        fecha = None
    return fecha

def parsea_addons(addons:str)->list[str]:
    
    separados = addons.split(",")
    return separados

#Ejercicio 2
def suscripciones_mas_rentables(suscripciones: list[Suscripcion],
    n: int = 3,tipos_plan: set[str]|None = None) -> list[tuple[str, float]]:
        
        return sorted(((s.dni, importe(s)) for s in suscripciones
                      if tipos_plan == None or s.tipo_plan in tipos_plan), 
        key = lambda t: t[1], reverse = True)[:n]
    
def duracion_dias(sus:Suscripcion)->int:
    fecha_fin = sus.fecha_fin
    if sus.fecha_fin is None:
        fecha_fin = date(2015,1,15)
    return (fecha_fin-sus.fecha_inicio).days
    
    
def importe(sus: Suscripcion)->float:
    duracion = duracion_dias(sus)
    total= (sus.precio_mensual/30.0)*duracion
    return total



#Ejercicio 3 (1,5 puntos)
def plan_mas_perfiles(suscripciones: list[Suscripcion],
    fecha_ini: date|None = None,
    fecha_fin: date|None = None) -> tuple[str, int]:
    perfiles = defaultdict(int)
    for s in suscripciones:
        if (fecha_ini is None or s.fecha_inicio >= fecha_ini) and (fecha_fin is None or s.fecha_inicio <= fecha_fin):
                 perfiles[s.tipo_plan] += s.num_perfiles
    return max(perfiles.items(),key=lambda t:t[1])


#Ejerccicio 4
def media_dias_por_plan(suscripciones: list[Suscripcion]) -> dict[str, float]:
    diccionario = defaultdict(float)
    
    for s in suscripciones:
        if (s.fecha_fin is not None):
            duracion = (s.fecha_fin-s.fecha_inicio).days
            
            diccionario[s.tipo_plan] += 
    return diccionario
        
            
                