total = 0

while True:
    nombre = input("Nombre del producto: ")

    if nombre.lower() == "fin":
        break

    while True:
        try:
            precio = int(input("Precio: "))
            if precio > 0:
                break
            else:
                print("El precio debe ser mayor que cero")
        except ValueError:
            print("Escribe el precio del producto, por ejemplo 3000")

    while True:
        try:
            cantidad = int(input("cantidad: "))
            if cantidad > 0:
                break
            else:
                print("La cantidad debe ser mayor que cero")
        except ValueError:
            print("Escribe solo números, por ejemplo 3")

    subtotal = precio * cantidad
    print("Subtotal de", nombre, ":", subtotal)

    total = total + subtotal

print("Total a pagar:", total)

while True:
    try:
        pago = int(input("¿Con cuánto paga el cliente? "))
    except ValueError:
        print("Escribe solo números, por ejemplo 10000")
        continue

    if pago < total:
        falta = total - pago
        print("No alcanza. Faltan:", falta)
    else:
        vuelto = pago - total
        print("Su vuelto es:", vuelto)
        break
