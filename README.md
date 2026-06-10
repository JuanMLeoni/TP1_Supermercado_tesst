📌 Descripción

Este repositorio contiene la resolución del Trabajo Práctico Integrador sobre Integración Continua (CI) utilizando:

🐍 Python
🧪 Pytest
⚙️ GitHub Actions

El proyecto implementa un sistema básico de procesamiento de compras de supermercado con automatización de pruebas y validación continua del código.

🧪 Pruebas Unitarias

Se implementaron pruebas automáticas con pytest para validar:

✅ Cálculos de importes
✅ Procesamiento de sucursales
✅ Productos más vendidos
✅ Manejo de datos inválidos

⚙️ Integración Continua (CI)

[!IMPORTANT]
El proyecto utiliza GitHub Actions para ejecutar automáticamente la suite de tests en cada Pull Request.

🔒 Protección de Rama

[!WARNING]
La rama main está protegida.

✔ Solo se aceptan cambios mediante Pull Requests
✔ Todos los tests deben pasar correctamente antes del merge

📋 Requisitos Previos

Antes de ejecutar el proyecto, necesitás tener instalado:
```bash
Python 3.8 o superior
pip
```
📥 Instalación
1️⃣ Clonar el repositorio
```bash
git clone https://github.com/TU_USUARIO/TP1_Supermercado_tesst.git
```

2️⃣ Entrar al proyecto

```bash
cd TP1_Supermercado_tesst
```

3️⃣ Instalar dependencias
```bash
pip install -r requirements.txt
```
🧪 Ejecución de Tests
Ejecutar todos los tests
```bash
pytest
```
🔄 Flujo de Trabajo (Workflow)

El proyecto sigue un flujo basado en Pull Requests.


<img width="903" height="154" alt="image" src="https://github.com/user-attachments/assets/6bd8d89e-ac0c-46e2-abb4-41a1fc13242f" />


📂 Estructura del Proyecto


```bash
📦 proyecto
 ┣ 📜 comprasWA.py
 ┣ 📜 test_comprasWA.py
 ┣ 📜 Compras.csv
 ┣ 📜 requirements.txt
 ┗ 📜 README.md
```

✅ Tecnologías Utilizadas
Python
Pandas
Pytest
GitHub Actions

