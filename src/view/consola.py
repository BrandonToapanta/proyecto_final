class Consola:
    """
    Se encarga de mostrar la información al usuario y
    leer los datos ingresados por teclado.
    """

    def mostrar_menu(self):
        """
        Muestra el menú principal.
        """

        print("\n" + "=" * 50)
        print("      GENERADOR DE CONTRASEÑAS SEGURAS")
        print("=" * 50)
        print("1. Configurar contraseña")
        print("2. Generar contraseña")
        print("3. Salir")

        return input("\nSeleccione una opción (1-3): ")

    def configurar(self, configuracion):
        """
        Permite modificar la configuración.
        """

        print("\n" + "=" * 50)
        print("CONFIGURACIÓN")
        print("=" * 50)

        while True:

            try:

                longitud = int(
                    input(
                        "\nIngrese la longitud de la contraseña (mínimo 4): "
                    )
                )

                if longitud >= 4:
                    configuracion.longitud = longitud
                    break

                print("La longitud debe ser mayor o igual a 4.")

            except ValueError:

                print("Debe ingresar únicamente números.")

        print("\nResponda con S para Sí o N para No.\n")

        configuracion.usar_mayusculas = (
            input("¿Desea incluir letras mayúsculas? (S/N): ")
            .strip()
            .upper() == "S"
        )

        configuracion.usar_minusculas = (
            input("¿Desea incluir letras minúsculas? (S/N): ")
            .strip()
            .upper() == "S"
        )

        configuracion.usar_numeros = (
            input("¿Desea incluir números? (S/N): ")
            .strip()
            .upper() == "S"
        )

        configuracion.usar_simbolos = (
            input("¿Desea incluir símbolos? (S/N): ")
            .strip()
            .upper() == "S"
        )

        configuracion.quitar_confusos = (
            input("¿Desea eliminar caracteres confusos (O, 0, I, l, 1)? (S/N): ")
            .strip()
            .upper() == "S"
        )

        print("\nConfiguración guardada correctamente.")

    def mostrar_resultado(self, contrasena, entropia, errores):
        """
        Muestra la contraseña generada y su evaluación.
        """

        print("\n" + "=" * 50)
        print("CONTRASEÑA GENERADA")
        print("=" * 50)

        print(f"\n{contrasena}")

        print(f"\nEntropía: {round(entropia, 2)} bits")

        print("\nResultado:")

        if len(errores) == 0:

            print("La contraseña es segura.")

        else:

            print("La contraseña tiene los siguientes problemas:")

            for error in errores:

                print(f"- {error}")

    def menu_generar(self):
        """
        Pregunta si desea generar otra contraseña.
        """

        print("\n")
        print("1. Generar otra contraseña")
        print("2. Volver al menú principal")

        return input("\nSeleccione una opción (1-2): ")