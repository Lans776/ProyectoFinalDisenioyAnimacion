#Clase para el suelo
from ursina import * 

class Baldosa(Entity):
    def __init__(self,centro_x=0,centro_y=0,centro_z=0):
        super().__init__()
        Entity(
        model="cube",position=(centro_x,centro_y,centro_z), 
        scale=(1,0.11,1), color=color.rgb(216,216,215) ,texture="white_cube",collider="box")
        #Bucle para el suelo
        for i in range(1,6):
            #Cambiamos el color
            if i%2==1:
                colorBaldosa=color.gray
            else:
                colorBaldosa=color.white    
            filaInicial=i
            for j in range(1,2*(i+1)):
                columnaInicial=-i
                if(j==1 or j==2*i+1):
                    for k in range(1,2*(i+1)):
                        Entity(
                        model="cube", scale=(1,0.11,1), color=colorBaldosa,texture="white_cube",
                        position=(columnaInicial+centro_x,centro_y,filaInicial+centro_z),collider="box")
                        columnaInicial+=1
                else:
                    Entity(
                        model="cube", scale=(1,0.11,1), color=colorBaldosa,texture="white_cube",
                        position=(columnaInicial+centro_x,centro_y,filaInicial+centro_z),collider="box")
                    Entity(
                        model="cube", scale=(1,0.11,1), color=colorBaldosa,texture="white_cube",
                        position=(-columnaInicial+centro_x,centro_y,filaInicial+centro_z),collider="box")
                filaInicial-=1    
                
class PisoUni(Entity):
    def __init__(self):
        super().__init__()
        Entity(model="cube", position=(0,0,57),scale=(75,0.11,80),color=color.gray,collider="box")