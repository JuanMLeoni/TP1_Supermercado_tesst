Sistema de Supermercado - Integración Continua (CI)

Este repositorio contiene la resolución del Trabajo Práctico Integrador sobre Integración Continua (CI) utilizando Python, GitHub y GitHub Actions.

El proyecto es un sistema básico de procesamiento de compras de un supermercado, al cual se le ha implementado un flujo de trabajo automatizado para garantizar la calidad del código.

Características del Proyecto

Código Fuente: Lógica de negocio para calcular totales, buscar productos más vendidos y validar datos del supermercado.

Pruebas Unitarias: Implementadas con pytest para validar automáticamente el correcto funcionamiento de las funciones principales.

Integración Continua (CI): Pipeline configurado con GitHub Actions que se ejecuta automáticamente en cada Pull Request.

Protección de Ramas: La rama main está protegida. Solo se aceptan cambios mediante Pull Requests que hayan pasado exitosamente todos los tests automatizados.

Requisitos Previos

Para ejecutar este proyecto localmente, necesitas tener instalado:

Python 3.8 o superior

pip (gestor de paquetes de Python)

Instalación

Clona este repositorio en tu máquina local:

git clone [https://github.com/TU_USUARIO/TU_REPOSITORIO.git](https://github.com/TU_USUARIO/TU_REPOSITORIO.git)


Navega al directorio del proyecto:

cd TU_REPOSITORIO


Instala las dependencias necesarias leyendo el archivo de requerimientos:

pip install -r requirements.txt


Ejecución de las Pruebas (Tests)

Para correr las pruebas unitarias localmente y verificar que todo el sistema funciona correctamente, ejecuta el siguiente comando en la raíz del proyecto:

pytest


Si deseas ver un reporte más detallado de los tests, puedes ejecutar:

pytest -v


Flujo de Trabajo (Workflow)

Este repositorio utiliza un flujo de trabajo basado en Pull Requests:

No se permiten commits directos a la rama main.

Toda nueva característica o corrección debe realizarse en una rama secundaria (feature-branch).

Al abrir un Pull Request hacia main, GitHub Actions ejecutará automáticamente la suite de tests.

El "Merge" solo se habilitará si todos los tests pasan con éxito.