def clasificar_compromiso(duracion_seg, numero_clics):
    if duracion_seg > 180 and numero_clics > 8:
        return "Alto"
    elif duracion_seg < 60 or numero_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def evaluar_sesiones(matriz_sesiones):
    resultados = []
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        clasificacion = clasificar_compromiso(duracion, clics)
        resultados.append([id_cliente, clasificacion])
    return resultados


def mostrar_informe(resultados):
    print("=" * 48)
    print("INFORME DE COMPROMISO POR SESIÓN DE CLIENTE")
    print("=" * 48)
    print(f"{'ID del Cliente':<20} {'Clasificación':<15}")
    print("-" * 48)
    for fila in resultados:
        id_cliente, clasificacion = fila
        print(f"{id_cliente:<20} {clasificacion:<15}")
    print("=" * 48)


def main():
    sesiones_clientes = [
        ["CLI-001", 240, 12],
        ["CLI-002", 45, 5],
        ["CLI-003", 120, 2],
        ["CLI-004", 150, 6],
        ["CLI-005", 310, 15],
        ["CLI-006", 180, 8],
    ]
    resultados_compromiso = evaluar_sesiones(sesiones_clientes)
    mostrar_informe(resultados_compromiso)


if __name__ == "__main__":
    main()
