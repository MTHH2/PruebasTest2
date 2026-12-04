# Respuestas · Parte 2

## Ejercicio 2.1

Al probar la cuenta en cero, el resultado de la propina también fue cero. Es un caso límite porque la cuenta no tiene ningún valor, pero la función debe poder manejarlo sin generar errores.

## Ejercicio 2.2

El match sirve para comprobar que el mensaje del error contenga una palabra específica. Cuando lo cambié de "negativa" a "positiva", la prueba falló porque el mensaje que genera la función no contiene esa palabra.

## Diferencia entre try/except y pytest.raises

try/except se utiliza para controlar los errores cuando se ejecuta el programa. pytest.raises sirve para comprobar en una prueba que ocurra el error que se espera.

## Reflexión

No solamente se deben probar los resultados correctos, también hay que revisar qué pasa cuando se ingresan datos incorrectos. Así se puede comprobar que la función responda como debe y que los errores tengan el mensaje esperado.