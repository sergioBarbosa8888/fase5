# sergio alejandro barbosa calderon
# Grupo: 213022_1187
# Programa: Ingeniería electronica
# [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
#  con 4 filas con diferentes recursos y 5 columnas con los días de la semana,
#  donde cada celda contiene un número entero que representa la cantidad de horas que se dedicaron a ese recurso en ese día.

def sumar_horas(fila):
    return sum(fila[1:])


def clasificar_horas(total_horas):
    if total_horas > 40:
        print(f"Sobretiempo: {total_horas - 40} horas.")
    else:
        print("Horario estandar.")


print("\nMatriz cantidad de horas completadas por recurso durante la semana")
matriz = []

recursos = 4
dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

for i in range(recursos):
    nombre_recurso = input(
        "\nIngrese el nombre del recurso " + str(i + 1) + ": "
    )
    fila = [nombre_recurso]

    for dia in dias:
        valor = -1
        while valor < 0 or valor > 23:
            try:
                valor = int(input(
                    "Horas trabajadas en " + dia + ": "
                ))
            except ValueError:
                print("Error: ingrese un numero entero.")
                continue

            if valor < 0:
                print("Error: el valor debe ser un entero mayor o igual que 0.")
            elif valor > 23:
                print("Error: el valor debe ser un entero menor que 24.")
                
        fila.append(valor)

    matriz.append(fila)

print("\nMatriz registrada:")
print(["Nombre del Recurso", "Lunes", "Martes", "Miércoles", "Jueves", "Viernes"])

for fila in matriz:
    print(fila)

print("\nHoras por recurso:")
for fila in matriz:
    total_horas = sumar_horas(fila)
    print(f"{fila[0]}: {total_horas} horas.")
    clasificar_horas(total_horas)