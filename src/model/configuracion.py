class Configuracion:
    """
    Guarda todas las opciones elegidas por el usuario.
    """

    def __init__(self):

        # Longitud de la contraseña
        self.longitud = 12

        # Tipos de caracteres
        self.usar_mayusculas = True
        self.usar_minusculas = True
        self.usar_numeros = True
        self.usar_simbolos = True

        # Eliminar caracteres similares
        self.quitar_confusos = False