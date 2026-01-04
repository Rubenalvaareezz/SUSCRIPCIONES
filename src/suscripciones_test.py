from suscripciones import *

ruta = "C:/Users/ruben/OneDrive/Escritorio/UNIVERSIDAD/PROGRAMACIIÓN/SUSCRIPCIONES/data/CSV de la sesión 3"
lectura = lee_suscripciones(ruta)
for e in lectura:
    print(e)
    
ejercicio2 = suscripciones_mas_rentables(lectura,n=3, tipos_plan={"Básico"})
print(ejercicio2)