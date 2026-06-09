import pandas as pd
import pytest

from comprasWA import (
    cargar_datos,
    procesar_producto,
    procesar_sucursal
)


# TEST 1
def test_cargar_datos():
    df = cargar_datos("Compras.csv")

    assert not df.empty
    assert len(df.columns) == 6


# TEST 2
def test_primer_producto_cantidad():
    df = cargar_datos("Compras.csv")

    i, cantidad, importe = procesar_producto(df, 0, "P100")

    assert cantidad == 4015


# TEST 3
def test_primer_producto_importe():
    df = cargar_datos("Compras.csv")

    i, cantidad, importe = procesar_producto(df, 0, "P100")

    assert importe == 1063022.53


# TEST 4
def test_primer_producto_indice():
    df = cargar_datos("Compras.csv")

    i, cantidad, importe = procesar_producto(df, 0, "P100")

    assert i == 48


# TEST 5
def test_primera_sucursal_total():
    df = cargar_datos("Compras.csv")

    i, total = procesar_sucursal(df, 0)

    assert total == 59217588.74999999


# TEST 6
def test_primera_sucursal_indice():
    df = cargar_datos("Compras.csv")

    i, total = procesar_sucursal(df, 0)

    assert i == 987


# TEST 7
def test_dataframe_tiene_10000_filas():
    df = cargar_datos("Compras.csv")

    assert len(df) == 10000


# TEST 8
# Verifica que el cálculo total de una compra sea correcto
def test_calculo_total_compra():

    cantidad = 5
    precio = 100.50

    total = cantidad * precio

    assert total == 502.5


# TEST 9
# Verifica cuál es el producto más vendido
def test_producto_mas_vendido():

    df = cargar_datos("Compras.csv")

    producto_mas_vendido = (
        df.groupby("PRCOD")["PRCANT"]
        .sum()
        .idxmax()
    )

    cantidad_maxima = (
        df.groupby("PRCOD")["PRCANT"]
        .sum()
        .max()
    )

    assert producto_mas_vendido == "P105"
    assert cantidad_maxima == 26713


# TEST 10
# Verifica manejo de datos inválidos
def test_precio_invalido():

    datos = {
        "PRSUC": [1],
        "PRCOD": ["P100"],
        "PRCANT": [5],
        "PRPRE": ["hola"]
    }

    df = pd.DataFrame(datos)

    with pytest.raises(ValueError):
        precio = float(df["PRPRE"][0])