import pandas as pd

falla sarasa

def cargar_datos(ruta_archivo):
    return pd.read_csv(ruta_archivo)


def procesar_producto(df, i, producto):
    cantidad_total = 0
    importe_total = 0

    while i < len(df) and df['PRCOD'][i] == producto:
        cantidad = df['PRCANT'][i]
        precio = df['PRPRE'][i]

        cantidad_total += cantidad
        importe_total += cantidad * precio

        i += 1

    importe_total = round(importe_total, 2)

    return i, cantidad_total, importe_total

error 

def procesar_sucursal(df, i):
    sucursal = df['PRSUC'][i]

    print(f"\nSucursal: {sucursal}")

    cantidad_sucursal = 0

    mayor_importe = 0
    menor_importe = 0

    producto_mayor = ""
    producto_menor = ""

    total_importe_sucursal = 0

    while i < len(df) and df['PRSUC'][i] == sucursal:

        producto = df['PRCOD'][i]

        i, cantidad, importe = procesar_producto(df, i, producto)

        cantidad_sucursal += cantidad
        total_importe_sucursal += importe

        if importe > mayor_importe:
            mayor_importe = importe
            producto_mayor = producto

        if importe < menor_importe or menor_importe == 0:
            menor_importe = importe
            producto_menor = producto

        print(
            f"Producto: {producto} - "
            f"Cantidad: {cantidad} - "
            f"Importe Total: {importe}"
        )

    print(f"Cantidad x Sucursal: {cantidad_sucursal}")
    print(
        f"Producto con mayor importe: "
        f"{producto_mayor}, importe: {mayor_importe}"
    )
    print(
        f"Producto con menor importe: "
        f"{producto_menor}, importe: {menor_importe}"
    )

    return i, total_importe_sucursal


def procesar_compras(df):
    i = 0

    cantidad_sucursales = 0
    total_importe_general = 0

    while i < len(df):

        cantidad_sucursales += 1

        i, total_sucursal = procesar_sucursal(df, i)

        total_importe_general += total_sucursal

    print("\n--- RESULTADO FINAL ---")
    print(f"Cantidad Total de Sucursales: {cantidad_sucursales}")
    print(f"Total Importe General: {round(total_importe_general, 2)}")


def main():
    df = cargar_datos('Compras.csv')
    procesar_compras(df)


if __name__ == "__main__":
    main()

holamundo