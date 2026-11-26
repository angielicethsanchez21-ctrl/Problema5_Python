# Problema 5: Registro de horas trabajadas

def calcular_jornada(recurso):
    total_horas = sum(recurso[1:])
    
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    
    return total_horas, clasificacion


# Crear matriz para registrar 4 recursos
matriz = []

dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

print("REGISTRO DE HORAS TRABAJADAS")
print("----------------------------")

for i in range(4):
    nombre = input(f"\nIngrese el nombre del recurso {i + 1}: ")
    recurso = [nombre]

    for dia in dias:
        horas = float(input(f"Horas trabajadas el {dia}: "))
        recurso.append(horas)

    matriz.append(recurso)


# Mostrar resultados
print("\nRESULTADOS DE LA JORNADA LABORAL")
print("---------------------------------")

for recurso in matriz:
    total, clasificacion = calcular_jornada(recurso)

    print(f"Recurso: {recurso[0]}")
    print(f"Total de horas semanales: {total}")
    print(f"Clasificación: {clasificacion}")
    print("---------------------------------")