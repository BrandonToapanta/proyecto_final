from model.configuracion import Configuracion
from model.generador import Generador
from model.evaluador import Evaluador
from view.consola import Consola


class PasswordController:
    """
    Controlador principal del programa.
    """

    def __init__(self):

        self.configuracion = Configuracion()
        self.generador = Generador()
        self.evaluador = Evaluador()
        self.consola = Consola()

    def iniciar(self):

        while True:

            opcion = self.consola.mostrar_menu()

            if opcion == "1":

                self.consola.configurar(self.configuracion)

            elif opcion == "2":

                self.generar()

            elif opcion == "3":

                print("\nGracias por utilizar el programa.")
                break

            else:

                print("\nOpción inválida.")

    def generar(self):
        """
        Genera y evalúa contraseñas.
        """

        while True:

            alfabeto = self.generador.construir_alfabeto(
                self.configuracion
            )

            if len(alfabeto) == 0:

                print("\nDebe seleccionar al menos un tipo de carácter.")

                return

            contrasena = self.generador.crear_contrasena(
                self.configuracion
            )

            entropia = self.evaluador.calcular_entropia(
                self.configuracion.longitud,
                len(alfabeto)
            )

            errores = self.evaluador.evaluar(
                contrasena,
                entropia
            )

            self.consola.mostrar_resultado(
                contrasena,
                entropia,
                errores
            )

            opcion = self.consola.menu_generar()

            if opcion == "2":

                break

            elif opcion != "1":

                print("\nOpción inválida.")