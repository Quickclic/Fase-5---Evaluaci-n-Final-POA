matriz= [
    [1, 181, 7], [2, 300, 18], [3, 78, 6], [4, 59, 1], [5, 36, 2]
    ]

def compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"
for fila in matriz:
    duracion = fila[1]
    clics = fila[2]
    resultado = compromiso(duracion, clics)
    print(f"Usuario {fila[0]}: Duración={duracion}s, Clics={clics}, Compromiso={resultado}")


#JORGE LEONARDO DÍAZ GONZÁLEZ
#GRUPO 213022B_2201
#FUNDAMENTOS DE PROGRAMACIÓN












