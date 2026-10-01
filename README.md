# Urban Routes - Proyecto de Automatización de Pruebas UI

## Descripción del Proyecto

Este proyecto consiste en una suite de pruebas automatizadas E2E (End-to-End) para la aplicación web **Urban Routes**, diseñada para validar de manera integral el flujo de reserva de transporte urbano. 

Las pruebas cubren desde la configuración inicial del trayecto hasta la confirmación y asignación del conductor, garantizando que cada componente de la interfaz responda adecuadamente a las interacciones del usuario.

### Cobertura de Pruebas
- **Configuración de Ruta:** Inserción y validación de las direcciones de origen (`from`) y destino (`to`).
- **Selección de Tarifa:** Selección de la tarifa *Comfort* y verificación de su estado activo.
- **Verificación Telefónica:** Ingreso de número celular, captura automática del código SMS a través de logs de rendimiento y confirmación.
- **Método de Pago:** Inserción y vinculación de tarjeta de crédito (número y código CVV), con validación de cierre de modal.
- **Interacciones y Extras:** 
  - Redacción de un mensaje personalizado para el conductor.
  - Selección de opciones adicionales (manta y pañuelos).
  - Contador interactivo para la adición de productos (helados).
- **Confirmación del Pedido:** Solicitud final del taxi y espera explícita hasta la asignación del conductor con tiempo estimado.

---

## Tecnologías y Técnicas Utilizadas

- **Lenguaje:** Python 3.x
- **Framework de Pruebas:** Pytest
- **Herramienta de Automatización UI:** Selenium WebDriver
- **Patrón de Diseño:** **Page Object Model (POM)**
  - Separación clara entre localizadores/métodos de página (`pages.py`), funciones auxiliares (`helpers.py`), datos de prueba (`data.py`) y la suite de pruebas (`main.py`).
- **Aislamiento de Pruebas (Test Isolation):**
  - Implementación de `setup_method` y `teardown_method` para asegurar que cada caso de prueba ejecute una instancia limpia e independiente del navegador Chrome, evitando contaminación de datos entre escenarios.
- **Sincronización:** Uso de **Esperas Explícitas** (`WebDriverWait` y `expected_conditions`) para manejar el dinamismo de la interfaz de usuario.
- **Entorno de Desarrollo:** PyCharm / Git Bash.

---

## Estructura del Proyecto

```text
.
├── data.py          # Variables y datos de entrada para las pruebas (URLs, direcciones, teléfonos, tarjetas).
├── helpers.py       # Funciones auxiliares (ej. extracción del código SMS mediante logs de red).
├── pages.py         # Módulo POM con los localizadores (By) y métodos de interacción con la UI.
├── main.py          # Suite de pruebas automatizadas (TestUrbanRoutes) estructurada con Pytest.
└── README.md        # Documentación general del proyecto.

Requisitos Previos e Instrucciones de Ejecución
1. Requisitos Previos
Tener instalado Python 3.10+.

Tener instalado Google Chrome.

Entorno de terminal configurado (Git Bash o Terminal de PyCharm).

2. Instalación de Dependencias
Abre tu terminal en la raíz del proyecto y ejecuta:

Bash
pip install selenium pytest

3. Ejecución de las Pruebas
Ejecutar toda la suite de pruebas
Para ejecutar todas las pruebas automatizadas contenidas en main.py:

Bash
pytest main.py -v

Ejecutar una prueba específica de forma aislada
Si deseas validar un escenario individual (útil durante la depuración o desarrollo):

Bash
pytest main.py::TestUrbanRoutes::test_book_taxi_and_wait_for_driver -v

Generar reporte detallado en consola
Para ver la salida detallada de cada afirmación y tiempos de ejecución:

Bash
pytest -s -v main.py