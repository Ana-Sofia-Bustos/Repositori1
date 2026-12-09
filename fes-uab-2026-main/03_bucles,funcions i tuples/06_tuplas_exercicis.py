# 📝 Exercicis sobre tuples

# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.
ciutats = ("Girona", "Barcelona", "Madrid", "Paris", "Amsterdam")
print(ciutats[2])
print (ciutats[-2])

# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.
enters =(44,33,56,73,83,45,67,83,30,3)
numero3=enters.count(3)
print (numero3)

# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.
def tuplanova(tupla =(3,6,8,1,4,6,9)):
    nova = tuple(sorted(tupla)) # ordena la tupla tuple (sorted(tupla))
    return nova
resultat = tuplanova()
print (resultat)
