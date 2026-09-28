# Pruebas Automatizadas para Urban Routes

## Descripción del Proyecto
Este proyecto contiene una suite de pruebas automatizadas para la aplicación web **Urban Routes**. El objetivo principal es validar de principio a fin el flujo de solicitud de un taxi mediante la interfaz de usuario. Las pruebas simulan el comportamiento real, cubriendo acciones como:
* Establecer la ruta (origen y destino).
* Seleccionar la tarifa "Comfort".
* Ingresar y validar un número telefónico interceptando el código SMS del servidor.
* Agregar y enlazar una tarjeta de crédito gestionando el enfoque (focus) de los campos.
* Incluir un mensaje para el conductor y solicitar extras (manta, pañuelos y helados).
* Enviar la solicitud de viaje y esperar a que el sistema asigne un conductor.

Este proyecto fue desarrollado como parte de las prácticas de automatización en la formación de Quality Assurance (QA).

## Tecnologías y Técnicas Utilizadas
* **Lenguaje:** Python
* **Librerías / Frameworks:** Selenium WebDriver, Pytest
* **Entorno de Desarrollo IDE:** PyCharm
* **Técnicas de Automatización:**
  * **Page Object Model (POM):** Separación estructural de la lógica de interacción con la UI (clase `UrbanRoutesPage`) y la lógica de validación (clase `TestUrbanRoutes`) para escalar y mantener el código fácilmente.
  * **Esperas Explícitas (WebDriverWait):** Sincronización robusta del script con los tiempos de carga de la web, renderizado de botones y aparición de modales mediante Expected Conditions.
  * **Interceptación de Red:** Captura de registros de rendimiento (Network logs) de Chrome para aislar y extraer códigos SMS generados dinámicamente por la API trasera.

## Instrucciones para ejecutar las pruebas

1. **Preparar los archivos:**
   Asegúrate de tener clonado el repositorio y que los archivos `main.py` y `data.py` se encuentren en el directorio raíz.

2. **Configurar el entorno:**
   Abre el proyecto en PyCharm. Verifica que tu entorno virtual tenga instaladas las dependencias necesarias. Si no las tienes, instálalas desde la terminal integrada:
   ```bash
   pip install selenium pytest