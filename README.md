# Generador Seguro de Contraseñas con Arquitectura MVC

## Integrantes
* Brandon Ramiro Toapanta Basantes

## Fecha
28 de junio del 2026

## Objetivo del Sistema
Desarrollar una aplicación de escritorio robusta, basada en el patrón arquitectónico **Modelo-Vista-Controlador (MVC)**, cuyo propósito es facilitar la creación de contraseñas seguras mediante el uso de generadores criptográficos. El sistema permite al usuario configurar parámetros de complejidad personalizados, audita la robustez de las claves generadas mediante el cálculo de entropía de Shannon e identifica patrones de vulnerabilidad comunes para garantizar altos estándares de seguridad digital.

## Descripción de Funcionalidades

El sistema está compuesto por módulos independientes que garantizan la modularidad y escalabilidad del código:

* **Generación Criptográfica:** Utiliza la librería `secrets` para garantizar aleatoriedad de alta calidad, evitando la predictibilidad de los generadores pseudoaleatorios estándar.
* **Configuración Personalizada:** Permite al usuario definir la longitud de la contraseña, la inclusión de diversos grupos de caracteres (mayúsculas, minúsculas, números, símbolos) y la exclusión de caracteres visualmente ambiguos (como 'O' o '0').
* **Evaluación de Entropía:** Calcula matemáticamente la fortaleza de la contraseña en bits, ofreciendo una métrica objetiva sobre su seguridad.
* **Auditoría de Seguridad:** Analiza automáticamente la contraseña generada en busca de patrones predecibles, palabras comunes (ej. "admin", "password", "123") y longitud insuficiente, brindando retroalimentación técnica al usuario.
* **Interfaz Interactiva:** Implementa un menú de consola intuitivo que gestiona excepciones en tiempo real, garantizando que el flujo de ejecución sea estable incluso ante entradas de datos incorrectas por parte del usuario.



## Instalación

Para ejecutar el proyecto, asegúrate de tener instalado **Python 3.x** en tu sistema. Sigue estos pasos:

1. **Clonar el repositorio:**

    ```bash
   https://github.com/BrandonToapanta/proyecto_final.git
   ```

2. **Preparación:** No se requieren librerías externas adicionales, ya que el sistema utiliza librerías nativas de Python (`secrets`, `math`).
3. **Ejecución:** Abre una terminal en la carpeta raíz del proyecto y ejecuta el siguiente comando:

   ```bash
   python main.py
   ```