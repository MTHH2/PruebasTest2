@'
# Respuestas - Parte 3

## Ejercicio 3.1

Agregué cinco casos adicionales para comprobar la función `es_celular_colombiano`.

Los números 3999999999 y 3000000000 fueron aceptados porque cumplen con la validación. Los otros tres casos fueron rechazados porque estaban vacíos, tenían espacios o incluían el indicativo +57. 

## Ejercicio 3.2

Esperaba que el prefijo 0 generara la máscara 0.0.0.0 y que el prefijo 32 generara 255.255.255.255.

Al ejecutar las pruebas, los dos resultados fueron correctos. Esto permitió comprobar que la función también trabaja con los valores extremos.

## Ejercicio 3.3

El caso /30 ya estaba incluido y comprobaba que se podían utilizar 2 hosts. Para agregar el caso /29, añadí la combinación (29, 6) y el identificador "red /29".

Así pude comprobar que una red /29 permite 6 hosts útiles y que pytest muestra el nombre del caso al ejecutar las pruebas.

## Reflexión

Aprendí a utilizar pytest.mark.parametrize para probar varios datos sin tener que escribir una prueba diferente para cada uno. También aprendí a usar ids para identificar mejor los casos y a comprobar valores extremos y datos adicionales.
Al finalizar, ejecuté todas las pruebas del proyecto y obtuve 42 pruebas aprobadas.
