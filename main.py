
from back import *

mensajegenerico = """

elija saber los precios de las armas de conter de juguete:

1. Precio del ak
2. Precio de la m4
3. precio de la DK
4. precio de los cuchillos
5. salir del chat
"""

elije = input(mensajegenerico)

while elije != "5":

    print(elije_uno(elije))

    elije = input(mensajegenerico)
    


