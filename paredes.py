from ursina import *
#Creamos el edificio de la UMSA monoblock
class Monoblock(Entity):

    def __init__(self,x=0,z=0):
        super().__init__()
        self.rotation_y=180
        # Torre principal
        Entity(
            parent=self,
            model="cube",
            texture="white_cube",
            position=(x,25,z),
            scale=(18,50,10),
            color=color.orange
        )

        # Base
        Entity(
            parent=self,
            model="cube",
            texture="white_cube",
            position=(x,4,z),
            scale=(28,8,14),
            color=color.gray
        )

        # Ventanas izquierda
        for piso in range(15):

            y = 4 + piso*3

            for col in range(3):

                Entity(
                    parent=self,
                    model="cube",
                    texture="white_cube",
                    position=(x-6+col*2.5,y,z+5.2),
                    scale=(1.5,1.5,0.2),
                    color=color.azure
                )

        # Ventanas derecha
        for piso in range(15):

            y = 4 + piso*3

            for col in range(3):

                Entity(
                    parent=self,
                    model="cube",
                    texture="white_cube",
                    position=(x+1+col*2.5,y,z+5.2),
                    scale=(1.5,1.5,0.2),
                    color=color.azure
                )

        # Franja central
        for piso in range(15):

            y = 4 + piso*3

            Entity(
                parent=self,
                model="cube",
                texture="white_cube",
                position=(x,y,z+5.25),
                scale=(1,2.5,0.2),
                color=color.red
            )

        # Puerta
        Entity(
            parent=self,
            model="cube",
            texture="white_cube",
            position=(x,2,z+5.3),
            scale=(4,4,0.2),
            color=color.black
        )
        
#Machones gigantes
class Machon(Entity):

    def __init__(self,x,y,z):

        super().__init__()

        Entity(
            parent=self,
            model="cube",
            texture="brick",
            position=(x,y,z),
            scale=(3,8,3),
            color=color.yellow,
            collider="box"
        )
        
#Paredes laterales para delimitar la universidad        
class ParedLateral(Entity):

    def __init__(self,x,y,z):

        super().__init__()

        Entity(
            parent=self,
            model="cube",
            texture="brick",
            position=(x,y,z),
            scale=(1,3,30),
            color=color.yellow,
            collider="box"
        )