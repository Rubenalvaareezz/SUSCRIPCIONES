from suscripciones import *

ruta = "C:/Users/ruben/SUSCRIPCIONES/data/CSV de la sesión 3"
lectura = lee_suscripciones(ruta)
# for e in lectura:
#     print(e)
    
# ejercicio2 = suscripciones_mas_rentables(lectura,n=3, tipos_plan="Básico")
# print(ejercicio2)

# ejercicio3 = plan_mas_perfiles(lectura,None,None)
# print(ejercicio3)

ejercicio4 = media_dias_por_plan(lectura)
print(ejercicio4)

ejercicio5 = addon_mas_popular_por_año(lectura)
print(ejercicio5)