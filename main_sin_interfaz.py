from logic import ejecucion_funciones
from formatos import imprimir_todo
import sys
sys.stdout.reconfigure(encoding='utf-8')


if __name__ == "__main__":
    while True:
        
        simulacion_cristian=ejecucion_funciones(
            #20242373033
            f=71.3e6,
            A=4.73,
            #A=-3.6061,
            B=4.13,
            #B=-5.4172,            
            #phiA=291.297,
            #phiA=132.1632,
            phiB=31.73,
            Theta=63.46
            #Theta=45
            #Theta=0
            #Theta = 90 -- no existe
        )  
         
        simulacion_fredy=ejecucion_funciones(
            #20242373006
            f=71.4e6,
            A=1.73,
            B=4.13,
            phiA=324.916,
            #phiB=41.74,
            Theta=83.48
        )
        
        simulacion_julianny=ejecucion_funciones(
            #20242373027
            f=71.4e6,
            A=1.73,
            B=4.13,
            phiA=324.916,
            #phiB=41.74,
            Theta=83.48
        )
        
        simulacion_daniel=ejecucion_funciones(
            #20242373031
            f=71.4e6,
            A=1.73,
            B=4.13,
            phiA=324.916,
            #phiB=41.74,
            Theta=83.48
        )
        
        simulacion_jimmy = ejecucion_funciones(
            #20242373018
            f=71.1e6,
            A=4.73,
            B=4.11,
            phiA=324.916,
            phiB=11.71,
            #Theta=23.42
        )
        
        simulacion_amiga_yair= ejecucion_funciones(
            #20232373023
            f=71.3e6,
            A=4.73,
            B=4.13,
            #phiA=132.163,
            phiB=31.73,
            Theta=63.46
        )
        
        simulacion_yair= ejecucion_funciones(
            #20211373015
            f=71.3e6,
            A=4.73,
            B=4.13,
            #phiA=132.163,
            phiB=31.73,
            Theta=63.46
        )
        
        simulacion_alejandro= ejecucion_funciones(
            #
            f=71.3e6,
            A=4.73,
            B=4.13,
            #phiA=132.163,
            phiB=31.73,
            Theta=63.46
        )
        
        simulacion_amigo_primo= ejecucion_funciones(
            #20112273287
            f=71.3e6,
            A=4.73,
            B=4.13,
            #phiA=132.163,
            phiB=31.73,
            Theta=63.46
        )
        
        print_cristian = simulacion_daniel.resolver()
        imprimir_todo(print_cristian)
        #simulacion_caren.resolver()
        #simulacion_jimmy.resolver()        
        #simulacion_yair.resolver()
        input("en espera...")   