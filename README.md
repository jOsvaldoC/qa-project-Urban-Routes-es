# Proyecto de Pruebas Automatizadas - Urban Routes

Este proyecto contiene un conjunto de pruebas automatizadas E2E (End-to-End) para la aplicación web **Urban Routes**. Las pruebas validan el flujo completo para solicitar un taxi, desde la selección de la ruta hasta la asignación del conductor, utilizando Python, Selenium WebDriver y Pytest.

## Funcionalidades Probadas
* Configuración de la ruta (dirección de origen y destino).
* Selección de la tarifa "Comfort".
* Ingreso y validación de número de teléfono mediante simulación de código SMS.
* Configuración de un nuevo método de pago (Tarjeta de crédito).
* Adición de mensajes o instrucciones para el conductor.
* Selección de extras para el viaje (Manta y pañuelos, Helados).
* Envío de la solicitud de reserva y verificación de la asignación del vehículo.

## Estructura del Proyecto
* **`main.py`**: Contiene la implementación del patrón *Page Object Model* en la clase `UrbanRoutesPage` (localizadores y métodos de interacción) y la suite de pruebas automatizadas en la clase `TestUrbanRoutes`.
* **`data.py`**: Archivo de configuración que almacena los datos de prueba como la URL base, direcciones, información de contacto y detalles de pago.

## Requisitos Previos
* Python 3.x
* Navegador Google Chrome
* Selenium y Pytest instalados en tu entorno de desarrollo.

## Instalación

1. Clona este repositorio o descarga los archivos en tu máquina local.
2. Abre una terminal y navega hasta el directorio donde guardaste los archivos.
3. Instala las dependencias necesarias ejecutando el siguiente comando:
   ```bash
   pip install selenium pytest

Ejecución de las Pruebas
Una vez finalizada la instalación de las dependencias, asegúrate de estar ubicado en la carpeta raíz del proyecto en tu terminal. Para correr la suite completa, ejecuta el siguiente comando:

python -m pytest main.py -v

El parámetro -v (verbose) permitirá ver en la consola el progreso detallado y el resultado (PASSED/FAILED) de cada prueba individual.