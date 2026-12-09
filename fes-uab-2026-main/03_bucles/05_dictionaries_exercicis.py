###
# EXERCICIS (diccionaris)
###

# Exercici 1: Crear un diccionari
# Crea un diccionari anomenat estudiant amb les claus "nom", "edat" i "assignatures"
# (aquesta última, una llista amb tres assignatures). Imprimeix-lo.


estudiant ={
    "nom": "Sofia",
    "edat": 21,
    "assignatures" : ["catala", "angles", "castella"],   
}
print (estudiant)


# Exercici 2: Accedir i modificar
# Imprimeix la segona assignatura de l'estudiant i canvia'n l'edat a un valor nou.

estudiant ={
    "nom": "Sofia",
    "edat": 21,
    "assignatures" : ["catala", "angles", "castella"],   
}
print (estudiant["assignatures"][1])
estudiant["edat"]=23
print (estudiant ["edat"])


# Exercici 3: Afegir i eliminar
# Afegeix la clau "grau" a l'estudiant i elimina després la clau "edat" amb del.

estudiant ={
    "nom": "Sofia",
    "edat": 21,
    "assignatures" : ["catala", "angles", "castella"],   
    "grau": "telecos"
}
print (estudiant["assignatures"][1])
estudiant["edat"]=23
print (estudiant ["edat"])
del estudiant["edat"]
print (estudiant)

# Exercici 4: Comprovar claus
# Comprova amb in si existeixen les claus "nom" i "email" i imprimeix el resultat.
estudiant ={
    "nom": "Sofia",
    "edat": 21,
    "assignatures" : ["catala", "angles", "castella"],   
    "grau": "telecos"
}
print (estudiant["assignatures"][1])
estudiant["edat"]=23
print (estudiant ["edat"])
del estudiant["edat"]
print (estudiant)
print ("nom"in estudiant)
print ("email"in estudiant)

# Exercici 5: Recórrer un diccionari
# Recorre el diccionari amb un bucle for i items() i imprimeix cada parella com "clau: valor".
estudiant ={
    "nom": "Sofia",
    "edat": 21,
    "assignatures" : ["catala", "angles", "castella"],   
    "grau": "telecos"
}
print (estudiant["assignatures"][1])
estudiant["edat"]=23
print (estudiant ["edat"])
del estudiant["edat"]
print (estudiant)
print ("nom"in estudiant)
print ("email"in estudiant)
for clau, valor in estudiant.items():
    print (f"{clau}:{valor}")


# Exercici 6: Comptar paraules
# Donada la llista de paraules:
# paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
# Crea un diccionari que indiqui quantes vegades apareix cada paraula.
paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
comptador ={} #creo un diccionari buit
for paraula in paraules: # per cada volta miro si la paraula es troba dins el diccionari
    if paraula in comptador:
        comptador[paraula]+=1 # si es aixi i es troba, sumo 1 al valor que hi ha dins el diccionari per aixo sumo al diccionari
    else:
        comptador [paraula] =1 # si no hi es pues el creo i el poso a 1

