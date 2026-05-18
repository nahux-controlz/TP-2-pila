pila_mcu = []

pila_mcu.append(("Iron Man", 10))
pila_mcu.append(("Groot", 5))
pila_mcu.append(("Captain America", 9))
pila_mcu.append(("Rocket Raccoon", 6))
pila_mcu.append(("Black Widow", 8))
pila_mcu.append(("Doctor Strange", 6))
pila_mcu.append(("Gamora", 4))

pila_aux = []
posicion = 1

pos_rocket = -1
pos_groot = -1
mas_de_5 = []
pelis_viuda = 0
letras_cdg = []

while len(pila_mcu) > 0:
    personaje = pila_mcu.pop()
    nombre = personaje[0]
    cant_pelis = personaje[1]

    if nombre == "Rocket Raccoon":
        pos_rocket = posicion
    elif nombre == "Groot":
        pos_groot = posicion

    if cant_pelis > 5:
        mas_de_5.append(personaje)

    if nombre == "Black Widow" or nombre == "Viuda Negra":
        pelis_viuda = cant_pelis

    if nombre[0] == 'C' or nombre[0] == 'D' or nombre[0] == 'G':
        letras_cdg.append(nombre)

    pila_aux.append(personaje)
    posicion += 1

while len(pila_aux) > 0:
    pila_mcu.append(pila_aux.pop())

print("a. Posiciones en la pila:")
print("Rocket Raccoon: Posicion", pos_rocket)
print("Groot: Posicion", pos_groot)

print("\nb. Personajes en mas de 5 peliculas:")
for pj in mas_de_5:
    print(pj[0], "con", pj[1], "peliculas")

print("\nc. Peliculas en las que participo Black Widow:", pelis_viuda)

print("\nd. Personajes que empiezan con C, D o G:")
for nom in letras_cdg:
    print(nom)