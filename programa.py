import sqlite3

# a) Conexión y tabla: crea feria.db si no existe y la tabla solo si no existe
conexion = sqlite3.connect("feria.db")
cursor = conexion.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS intentos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        jugador TEXT NOT NULL,
        puntos INTEGER
    )
""")
conexion.commit()

# b) Menú que se repite hasta elegir Salir
opcion = ""
while opcion != "4":
    print("\n1. Registrar un intento")
    print("2. Ver todos los intentos")
    print("3. Consultar el total de intentos")
    print("4. Salir")
    opcion = input("Elegí una opción: ")

    if opcion == "1":
        # c) Registro y decisiones
        nombre = input("Nombre del jugador: ")
        puntaje = int(input("Puntaje (0 a 10): "))

        if puntaje >= 0 and puntaje <= 10:
            cursor.execute(
                "INSERT INTO intentos (jugador, puntos) VALUES (?, ?)",
                (nombre, puntaje),
            )
            conexion.commit()
            if puntaje >= 6:
                print("Desafío superado")
            else:
                print("Seguí practicando")
        else:
            print("Error: el puntaje debe estar entre 0 y 10. No se guardó.")

    elif opcion == "2":
        # d) Ver todos los registros con sus tres campos
        cursor.execute("SELECT id, jugador, puntos FROM intentos")
        for fila in cursor.fetchall():
            print(f"ID: {fila[0]} | Jugador: {fila[1]} | Puntos: {fila[2]}")

    elif opcion == "3":
        # d) Total con COUNT(*)
        cursor.execute("SELECT COUNT(*) FROM intentos")
        total = cursor.fetchone()[0]
        print("Total de intentos:", total)

    elif opcion == "4":
        print("Chau!")

    else:
        print("Opción no válida, probá de nuevo.")

# e) Cerrar la conexión al salir
conexion.close()

# Persistencia: cargué a Sol con 8 y a Nico con 4, intenté cargar a Sol con 12
# (no se guardó). Salí del programa, lo volví a ejecutar y en las opciones 2 y 3
# aparecieron los 2 intentos, porque los datos quedaron guardados en el archivo
# feria.db (no en la memoria del programa).