import math

class Evaluador:
    """
    Se encarga de calcular la seguridad de la contraseña.
    """

    def calcular_entropia(self, longitud, tamano_alfabeto):
        """
        Calcula la entropía de la contraseña.

        Fórmula:
        Entropía = Longitud × log2(Tamaño del alfabeto)
        """

        if longitud == 0 or tamano_alfabeto == 0:
            return 0

        return longitud * math.log2(tamano_alfabeto)

    def evaluar(self, contrasena, entropia):
        """
        Evalúa la contraseña y devuelve una lista con
        los problemas encontrados.
        """

        errores = []

        # Verificar longitud
        if len(contrasena) < 12:
            errores.append(
                "La contraseña debe tener al menos 8 caracteres."
            )

        # Verificar entropía
        if entropia < 60:
            errores.append(
                "La entropía es menor a 60 bits."
            )

        # Verificar patrones comunes
        patrones = [
            "123",
            "abc",
            "admin",
            "password",
            "qwerty"
        ]

        texto = contrasena.lower()

        for patron in patrones:

            if patron in texto:

                errores.append(
                    f"La contraseña contiene el patrón '{patron}'."
                )

                break

        return errores