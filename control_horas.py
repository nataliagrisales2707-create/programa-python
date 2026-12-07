#### Natalia Grisales Suárez ####
#### C.C. 1140419449 ####
#### Grupo: 213022_828 ####
#### Fase 5 - Evaluación Final POA - Problema 5 ####
#### Ingeniería de Sistemas ####
#### Código Fuente: autoría propia ####

# Matriz de horas trabajadas durante la semana.
# Formato de cada fila:
# [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
HORAS_SEMANA = [
    ["Ana García", 8, 9, 8, 10, 9],
    ["Luis Pérez", 7, 8, 8, 7, 8],
    ["Marta López", 9, 10, 9, 10, 9],
    ["Carlos Rojas", 8, 8, 8, 8, 8]
]

# Índice donde empiezan los días de la semana dentro de cada fila
PRIMER_DIA = 1

# Número de horas semanales a partir del cual se considera sobretiempo
LIMITE_JORNADA = 40


def calcular_horas_semanales(registro):
    """Calcula el total de horas trabajadas por un recurso en la semana.

    Args:
        registro: Fila de la matriz con el nombre del recurso y las horas
            trabajadas de lunes a viernes.

    Returns:
        El total de horas trabajadas durante la semana.
    """
    total_horas = 0

    for dia in range(PRIMER_DIA, len(registro)):
        total_horas = total_horas + registro[dia]

    return total_horas


def clasificar_jornada(total_horas):
    """Clasifica la jornada laboral según el total de horas semanales.

    Args:
        total_horas: Total de horas trabajadas en la semana.

    Returns:
        "Sobretiempo" si supera el límite establecido,
        "Horario estándar" en caso contrario.
    """
    if total_horas > LIMITE_JORNADA:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def generar_informe_jornadas(matriz_horas):
    """Genera el informe semanal de horas y jornada de cada recurso.

    Los registros incompletos o con datos no numéricos no detienen el
    informe: se reportan y el proceso continúa con los demás recursos.

    Args:
        matriz_horas: Matriz con los recursos y sus horas diarias.
    """
    print("===== INFORME SEMANAL DE HORAS TRABAJADAS =====")

    for registro in matriz_horas:
        try:
            nombre = registro[0]

            total_horas = calcular_horas_semanales(registro)
            jornada = clasificar_jornada(total_horas)

            print(f"Recurso: {nombre} | Horas semanales: {total_horas} | Jornada: {jornada}")

        except (IndexError, TypeError):
            print(f"Registro ignorado por datos incompletos o no numéricos: {registro}")


generar_informe_jornadas(HORAS_SEMANA)
