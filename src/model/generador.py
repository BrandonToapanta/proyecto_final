import secrets

class Generador:
    """
    Se encarga de generar una contraseña segura.
    """

    def construir_alfabeto(self, configuracion):
        """
        Crea el conjunto de caracteres que podrá utilizar
        la contraseña según la configuración del usuario.
        """

        mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        minusculas = "abcdefghijklmnopqrstuvwxyz"
        numeros = "0123456789"
        simbolos = "!@#$%^&*()_+-=[]{}|;:,.<>?"

        # Eliminar caracteres que pueden confundirse
        if configuracion.quitar_confusos:

            mayusculas = mayusculas.replace("O", "").replace("I", "")
            minusculas = minusculas.replace("l", "")
            numeros = numeros.replace("0", "").replace("1", "")
            simbolos = simbolos.replace("|", "")

        alfabeto = ""

        if configuracion.usar_mayusculas:
            alfabeto += mayusculas

        if configuracion.usar_minusculas:
            alfabeto += minusculas

        if configuracion.usar_numeros:
            alfabeto += numeros

        if configuracion.usar_simbolos:
            alfabeto += simbolos

        return alfabeto

    def agregar_caracteres_obligatorios(self, configuracion, caracteres):
        """
        Agrega al menos un carácter de cada tipo seleccionado.
        """

        mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        minusculas = "abcdefghijklmnopqrstuvwxyz"
        numeros = "0123456789"
        simbolos = "!@#$%^&*()_+-=[]{}|;:,.<>?"

        if configuracion.quitar_confusos:

            mayusculas = mayusculas.replace("O", "").replace("I", "")
            minusculas = minusculas.replace("l", "")
            numeros = numeros.replace("0", "").replace("1", "")
            simbolos = simbolos.replace("|", "")

        if configuracion.usar_mayusculas:
            caracteres.append(secrets.choice(mayusculas))

        if configuracion.usar_minusculas:
            caracteres.append(secrets.choice(minusculas))

        if configuracion.usar_numeros:
            caracteres.append(secrets.choice(numeros))

        if configuracion.usar_simbolos:
            caracteres.append(secrets.choice(simbolos))

    def crear_contrasena(self, configuracion):
        """
        Genera la contraseña utilizando la configuración elegida.
        """

        alfabeto = self.construir_alfabeto(configuracion)

        if len(alfabeto) == 0:
            return None

        caracteres = []

        # Agregar un carácter obligatorio de cada tipo
        self.agregar_caracteres_obligatorios(configuracion, caracteres)

        # Completar hasta alcanzar la longitud solicitada
        while len(caracteres) < configuracion.longitud:

            caracteres.append(
                secrets.choice(alfabeto)
            )

        # Mezclar el orden de los caracteres
        secrets.SystemRandom().shuffle(caracteres)

        # Convertir la lista en un texto
        return "".join(caracteres)