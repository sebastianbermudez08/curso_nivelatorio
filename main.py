import csv

# Función para realizar operaciones
def calcular_operacion(operacion, op1, op2):

    if operacion == "SUM":
        return op1 + op2

    elif operacion == "SUB":
        return op1 - op2

    elif operacion == "MUL":
        return op1 * op2

    elif operacion == "DIV":
        if op2 != 0:
            return op1 / op2
        else:
            return "Error"

    elif operacion == "POW":
        return op1 ** op2

    else:
        return "Operación inválida"


archivo_csv = "data/math_operations.csv"

filas_actualizadas = []

# Leer archivo CSV
with open(archivo_csv, mode='r', newline='') as archivo:

    lector = csv.DictReader(archivo)

    for fila in lector:

        operacion = fila['operation']
        op1 = float(fila['operand_1'])
        op2 = float(fila['operand_2'])

        resultado = calcular_operacion(operacion, op1, op2)

        fila['correct_result'] = resultado

        filas_actualizadas.append(fila)

# Guardar nuevamente el CSV
with open(archivo_csv, mode='w', newline='') as archivo:

    campos = ['operation', 'operand_1', 'operand_2', 'correct_result']

    escritor = csv.DictWriter(archivo, fieldnames=campos)

    escritor.writeheader()
    escritor.writerows(filas_actualizadas)

print("Archivo actualizado correctamente")