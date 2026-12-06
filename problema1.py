
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programacion
# Codigo del curso: 213022
# Fase 5 - Evaluacion Final POA
# Estudiante: Karen Manuela Diaz Quiroga
# Problema 1: Evaluacion del nivel de compromiso de clientes


# Funcion que determina el nivel de compromiso de una sesion
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Funcion que recorre la matriz y presenta los resultados
def generar_informe(sesiones):

    print("=" * 65)
    print("     INFORME DE COMPROMISO DE CLIENTES")
    print("=" * 65)

    print(f"{'ID Cliente':<15}{'Duracion (s)':<18}{'Clics':<12}{'Compromiso':<15}")
    print("-" * 65)

    for sesion in sesiones:

        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        compromiso = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente:<15}{duracion:<18}{clics:<12}{compromiso:<15}")

    print("=" * 65)
    print("Total de sesiones procesadas:", len(sesiones))
    print("=" * 65)


# Programa principal
# Matriz: ID del cliente, duracion en segundos y numero de clics

sesiones = [
    ["CL001", 240, 12],
    ["CL002", 45, 5],
    ["CL003", 120, 6],
    ["CL004", 200, 2],
    ["CL005", 300, 15],
    ["CL006", 180, 9],
    ["CL007", 181, 8],
    ["CL008", 60, 3],
    ["CL009", 59, 10],
    ["CL010", 181, 9]
]

# Llamado a la funcion que genera el informe
generar_informe(sesiones)
