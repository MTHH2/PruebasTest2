# Respuestas · Parte 1

## Ejercicio 1.2
Cambié el esperado a 19000 y la prueba claramente falló. El programa devolvió 18000.0 y la prueba esperaba 19000.
La falla estaba en la prueba, no en el programa, porque puse el valor mal a propósito. Lo corregí a 18000 y volvió a dar correcto.

## Ejercicio 1.3 (a)
Si el archivo se llama propinas_prueba.py pytest no ejecuta nada aparece un (collected 0 items).No empieza por test_ ni termina en _test, entonces no lo reconoce como archivo de pruebas.

## Ejercicio 1.3 (b)
Si la función se llama error_propina pytest la ignora y solo ejecuta la del 20%. Pytest solo ejecuta las funciones que empiezan por test_.
Es riesgoso porque no sale error y parece que todo está bien, pero esa prueba no se ejecutó. Es posible que se pase de largo si no se toma con la atención suficiente que deberia porque aparece 100% pero solo de 1 archivo, no de los dos.

## Reflexión
Aprendí a escribir la prueba. Se usa un  Preparar, Actuar y Afirmar.
Tambien a como leer un fallo: la flecha > muestra la línea y la E muestra lo recibido y lo esperado.
Cuando una prueba falla hay que revisar si el error está en el programa o en la prueba.
Los nombres importan, si no empiezan por test pytest no los ejecuta.