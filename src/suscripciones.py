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
        lista = []
        for e in suscripciones:
            if tipos_plan == None or e.tipo_plan in tipos_plan:
                importe_diario = e.precio_mensual/30
                fecha_fin =e.fecha_fin 
                if e.fecha_fin == None:
                    fecha_fin = date.today()
                    importe_mensual = importe_diario*(fecha_fin-e.fecha_inicio).days
                    lista.append((e.dni,importe_mensual))
        orden= sorted(lista, key = lambda t:t[1],reverse=True)
        return orden[:n]
