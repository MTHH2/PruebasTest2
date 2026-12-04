# Respuestas · Parte 4

## Ejercicio 4.1

Agregué 10 productos con precios desde 1000 hasta 10000. Después comprobé que el carrito tuviera 10 unidades y que el total fuera 55000. La prueba pasó correctamente.

## Ejercicio 4.2

Creé una fixture llamada carrito_con_descuento_pendiente en conftest.py. Esta prepara un carrito con un producto de 80000 y luego hice una prueba para comprobar que ese fuera su total.

## ¿Qué es una fixture y para qué sirve?

Es una función que prepara los datos que necesita una prueba. Sirve para no tener que escribir la misma preparación varias veces.

## ¿Por qué cada prueba recibe un carrito nuevo?

Porque así cada prueba trabaja por separado y los cambios que se hacen en un carrito no afectan los resultados de las demás pruebas.

## ¿Para qué sirve conftest.py?

Es el archivo donde se guardan las fixtures que pueden utilizar varios archivos de pruebas, sin tener que importarlas manualmente.

## Reflexión

Las fixtures ayudan a organizar mejor las pruebas y evitan repetir código. También entendí que conftest.py permite compartir esa preparación y que cada prueba pueda trabajar con sus propios datos.