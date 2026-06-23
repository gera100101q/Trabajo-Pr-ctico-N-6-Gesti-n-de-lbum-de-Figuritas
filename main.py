from logica_album import Album, Sobre

def main():
    mi_album = Album("Coleccionista")
    sobre_actual = None

    while True:
        print("\n" + "=" * 50)
        print("          GESTIÓN DE ÁLBUM DE FIGURITAS")
        print("=" * 50)
        print("1. Abrir sobre")
        print("2. Pegar figuritas del sobre actual")
        print("3. Ver estado del álbum")
        print("4. Ver cuántas faltan para completar (100%)")
        print("5. Salir")
        op = input("Opción: ").strip()

        # ------------------------------------------------------------------
        # Opción 1: Abrir un nuevo sobre
        # ------------------------------------------------------------------
        if op == "1":
            sobre_actual = Sobre()
            print("\n¡Abriste un sobre! Contenido:")
            print(sobre_actual)   # usa __str__ de Sobre

        # ------------------------------------------------------------------
        # Opción 2: Pegar las figuritas del sobre actual en el álbum
        # ------------------------------------------------------------------
        elif op == "2":
            if sobre_actual is None:
                print("\nNo tenés sobres abiertos. Abrí uno primero (opción 1).")
                continue

            pegadas = 0
            repetidas = 0
            for f in sobre_actual.contenido:
                if mi_album.pegar_figurita(f):
                    print(f"✓ Pegaste a {f.jugador} (ID {f.id})")
                    pegadas += 1
                else:
                    print(f"✗ {f.jugador} (ID {f.id}) ya estaba en el álbum.")
                    repetidas += 1

            print(f"\nResumen: {pegadas} figurita(s) nueva(s) pegada(s), "
                  f"{repetidas} repetida(s).")
            # Una vez pegadas, el sobre se descarta
            sobre_actual = None
            print("El sobre ha sido descartado.")

        # ------------------------------------------------------------------
        # Opción 3: Mostrar el estado del álbum
        # ------------------------------------------------------------------
        elif op == "3":
            print("\n" + "-" * 50)
            mi_album.mostrar_album()
            print("-" * 50)

        # ------------------------------------------------------------------
        # Opción 4: Mostrar únicamente el número de faltantes
        # ------------------------------------------------------------------
        elif op == "4":
            faltan = mi_album.contar_faltantes()
            total = 100  # o usar TOTAL_FIGURITAS
            completado = total - faltan
            porcentaje = (completado * 100) // total
            print(f"\nFiguritas pegadas: {completado}/{total}")
            print(f"Faltan: {faltan} figurita(s)")
            print(f"Progreso: {porcentaje}% completado")

        # ------------------------------------------------------------------
        # Opción 5: Salir
        # ------------------------------------------------------------------
        elif op == "5":
            print("\n¡Gracias por usar el sistema! ¡A seguir coleccionando!")
            break

        else:
            print("\nOpción inválida. Intente nuevamente (1-5).")

if __name__ == "__main__":
    main()
