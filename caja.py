total = 0

while True:
    nombre = input("Nombre del producto: ")

    if nombre.lower() == "fin":
        break

    precio = int(input("Precio: "))
    cantidad = int(input("cantidad: "))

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
        print("No te alcanza. Faltan:", falta)
    else:
        vuelto = pago - total
        print("Su vuelto es:", vuelto)
        break
