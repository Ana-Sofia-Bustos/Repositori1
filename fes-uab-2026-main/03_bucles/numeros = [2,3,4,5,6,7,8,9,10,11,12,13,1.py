def mostrar_perfil(**kwargs):
    for clau,valor in kwargs.items():
        print (f"{clau}:{valor}")
print (mostrar_perfil(nom="sofia", edat=21, grau="telecos"))