from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
from piso import Baldosa, PisoUni
from paredes import *
from persona import Persona
app = Ursina()

def input(key):
    if key == "q": quit()

visor = FirstPersonController()

# Generación del suelo
for i in range(-1, 2):
    for j in range(-1, 2):
        Baldosa(11*i, 0, 11*j)

PisoUni()



visor.position = (0,5,0)
Monoblock(0,-50)
ParedLateral(-15,1.5,35)

ParedLateral(15,1.5,35)

Machon(-15,2.5,20)
Machon(15,2.5,20)
#Color del cielo
Sky(color=color.azure)

#Generacion de personas

personas=[]
for i in range(10):
    personas.append(
        Persona(random.randint(-10,40),random.randint(10,40))
    )
    
#Utilizamos update para actualizar cada frame

def update():
    for persona in personas:
        persona.z+=time.dt * persona.velocidad
        #Si la persona supera los limites esta se transladara atrasd
        if persona.z>60:
            persona.z=15
        
app.run()