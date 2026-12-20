# Caja para tienda de barrio

Programa de consola en Python que registra los productos de una venta, calcula el total a pagar y el vuelto del cliente.

## Funciones
- Registro de varios productos con precio y cantidad
- Subtotal por producto y total de la venta
- Finaliza el registro al escribir `fin`, en mayúsculas o minúsculas
- Avisa cuánto falta si el pago no alcanza
- Calcula el vuelto
- Vuelve a preguntar si en el pago se escribe algo que no es un número entero
- Rechaza texto, vacíos, ceros y negativos en precio y cantidad

## Tecnologías
- Python 3

## Cómo ejecutarlo
1. Descarga o clona este repositorio
2. Abre una terminal en la carpeta del proyecto
3. Ejecuta `python caja.py`

## Mejoras pendientes
- Validar texto en precio y cantidad
- Rechazar valores negativos
- Aceptar pagos por partes

## Lo que aprendí
Ticket 01
- A pensar los pasos antes de escribir el código
- A hacer que el programa repita una tarea (`while`)
- A hacer que el programa tome decisiones (`if/else`)
- A evitar que se cierre si escriben letras en el pago (`try/except`)
- A probar qué pasa en situaciones poco comunes, como un pago exacto
Ticket 02
- A repetir una pregunta hasta que el dato esté bien, usando un ciclo dentro de otro ciclo
- A rechazar datos que no sirven (negativos, ceros, letras o vacíos) para que el programa no se cierre ni calcule mal
- A probar el programa como lo haría un usuario descuidado, para encontrar errores antes de entregarlo
- A revisar que los símbolos de comparación (`>`, `<`, `>=`) estén en el sentido correcto
