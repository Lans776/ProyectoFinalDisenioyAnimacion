from ursina import *
import random


#Creamos una clase persona
class Persona(Entity):
    

    def __init__(self , x , z):
        super().__init__()
        
        self.velocidad=random.uniform(1,3)
        #Cabeza
        Entity(parent =self,
               model="sphere",
               scale=.8,
               position=(0,3,0),
               color=color.peach
               )
        
        #Torso
        
        Entity(
            parent=self,
            model="cube",
            scale=(1,1.8,.6),
            position=(0,1.6,0),
            color=random.choice([
             color.red,
                color.blue,
             color.green,
             color.yellow,
             color.orange,
                color.azure
                ])
        )
        #Pierna izquierda
        Entity(
            parent=self,
            model="cube", 
            scale=(0.3,1.2,.3),
            position=(-.25,.3,0),
            color=color.black
        )
        #Pierna derecha
        Entity(
            parent=self,
            model="cube", 
            scale=(0.3,1.2,.3),
            position=(.25,.3,0),
            color=color.black
        )
        