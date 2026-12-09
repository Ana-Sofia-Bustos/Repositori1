###
# EXERCICIS (funcions)
###

# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.

def saludar_a(nom="Sofia",salutacio="Hola"):
    print (salutacio,nom)
saludar_a()


# Exercici 2: Parell o senar
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.

numero = int (input ("ingressa un numero a evaluar:"))
def es_parell(numero):
    if numero %2==0:
        print(True)
    else:
        print (False)
es_parell()


# Exercici 3: Mitjana d'una llista
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.


def mitjana(numeros):
    suma = 0
    for num in numeros:
        suma += num
    
    resultat = suma / len(numeros)
    return resultat

# Ara cridem la funció passant-li una llista ja feta des de fora:
llista_prova = [10, 20, 30, 40, 50]
print(mitjana(llista_prova)) 


# Exercici 4: Suma amb *args
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.

def sumar_tot (*args):
    suma1 = 0
    for numero in args:
        suma1+=numero
    return suma1
print (sumar_tot(4,4))


# Exercici 5: Taula de multiplicar
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().

def taula_multiplicar():
    numero = int (input("ingressa un numeron a multiplciar:"))
    taula =[]
    for num in range (1,11):
        multiplicacio= numero*num
        taula.append(multiplicacio)
    print (taula)
taula_multiplicar()


# Exercici 6: Informació amb **kwargs
# Crea una funció mostrar_perfil(**kwargs) que imprimeixi cada parella clau: valor.
# Crida-la amb les dades d'un estudiant (nom, edat, grau).
def mostrar_perfil(**kwargs):
    for clau,valor in kwargs.items():
        print (f"{clau}:{valor}")
print (mostrar_perfil(nom="sofia", edat=21, grau="telecos"))


# Exercici 7: Reconvertir exercicis anteriors
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.


