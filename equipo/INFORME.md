# El cofre

Juan Camilo Cano y Mariana Giraldo

## 1. El mundo

La cosa va así. Pixie entra a una casa, recoge las llaves que tiene a la mano y tiene que llegar al cofre. Cualquier llave abre cualquier puerta, pero apenas la usamos se gasta. Entonces toca mirar en qué puerta vale la pena usarla.

El estado es como decir «hasta acá vamos». Guarda las puertas que abrimos, el orden y si ya recogimos el cofre. Una decisión es lo que hacemos ahora. En el nivel 1 arrancamos con dos opciones, C o D. Si vamos por C, luego A y luego B, ya podemos recoger el cofre. Ese último paso cuenta aunque ahí ya no gastemos llave.

## 2. El arbol a mano

![Inicio del arbol del nivel 1](arbol_nivel1.jpeg)

En la foto dibujamos el arranque. Para ver cómo sigue, miramos la traza del nivel 1. Lo leemos de arriba hacia abajo. Cada equis es una puerta que intentamos abrir cuando ya no quedaban llaves.

~~~text
Inicio
├─ C
│  ├─ A
│  │  ├─ B → recoger el cofre ✓  /  ×
│  │  └─ D → ×  ×
│  └─ D    → ×  ×
└─ D       → ×  ×
~~~

Sin contar el inicio nos dan 7 nodos donde pudimos avanzar y 7 equis. Eso cuadra con los 7 pasos y los 7 tropiezos de la segunda generación. El cofre sale en cuatro decisiones, pero Pixie sigue probando las otras ramas por si hay otro camino.

## 3. Las reglas

**Regla 1.** Si no tengo llaves y quiero abrir una puerta, entonces esa decisión no lleva a ninguna solución.

Digamos que hay una llave al otro lado. Suena bien ir por ella, pero igual toca abrir primero y ¿con qué? Por eso descartamos esa puerta. Si el cofre ya está al alcance, ahí sí lo recogemos con las manos vacías. En el nivel 3 esta regla sola hizo 70 podas y nos quitó los 70 tropiezos. Los pasos quedaron en 40 porque la generación 2 ya se devolvía apenas fallaba el intento.

**Regla 2.** Si al abrir una puerta te quedarían menos llaves en total que puertas por abrir hasta el cofre, entonces esa decisión no lleva a ninguna solución.

Esta se entiende mejor con la puerta F del nivel 2. Listo, tenemos con qué abrirla. El problema viene después. Nos quedarían cero llaves en la mano y tres en el piso, y todavía faltan por lo menos cuatro puertas. Así consigamos las tres, nos falta una. Mejor guardamos la llave y probamos por otro lado. Si la cuenta da justo, sí dejamos que Pixie lo intente. En el nivel 3 esta regla sola hizo 9 podas y nos ahorró 33 pasos y 70 tropiezos.

## 4. La tabla

La 1 va a ciegas, la 2 va con hilo y a la 3 le pusimos «la que cuenta».

**Nivel 1**

| Generación        | Soluciones |  Pasos | Tropiezos | Deducciones | Podas |
|:------------------|-----------:|-------:|----------:|------------:|------:|
| 1 · A ciegas      |          1 |     48 |        14 |           0 |     0 |
| 2 · Con hilo      |          1 |      7 |         7 |           0 |     0 |
| 3 · La que cuenta |          1 |      4 |         0 |           0 |     4 |

**Nivel 2**

| Generación        | Soluciones |  Pasos | Tropiezos | Deducciones | Podas |
|:------------------|-----------:|-------:|----------:|------------:|------:|
| 1 · A ciegas      |          1 |   1723 |       659 |           0 |     0 |
| 2 · Con hilo      |          1 |     19 |        37 |           0 |     0 |
| 3 · La que cuenta |          1 |      5 |         0 |           0 |    12 |

**Nivel 3**

| Generación        | Soluciones |  Pasos | Tropiezos | Deducciones | Podas |
|:------------------|-----------:|-------:|----------:|------------:|------:|
| 1 · A ciegas      |          1 |   4219 |      1591 |           0 |     0 |
| 2 · Con hilo      |          1 |     40 |        70 |           0 |     0 |
| 3 · La que cuenta |          1 |      7 |         0 |           0 |     9 |

**Nivel 4**

| Generación        | Soluciones |  Pasos | Tropiezos | Deducciones | Podas |
|:------------------|-----------:|-------:|----------:|------------:|------:|
| 1 · A ciegas      |          1 |  20370 |      7346 |           0 |     0 |
| 2 · Con hilo      |          1 |     96 |       224 |           0 |     0 |
| 3 · La que cuenta |          1 |      7 |         0 |           0 |    16 |

En los cuatro niveles las tres encontraron una solución. En el nivel 3, con la segunda generación nos fuimos por un montón de puertas y terminamos con 40 pasos y 70 tropiezos. Con la tercera quedaron 7 pasos y cero tropiezos. Con solo 9 podas alcanzó porque, al descartar una puerta, también nos ahorramos todo lo que Pixie iba a intentar por ese lado.

## 5. Lo que salio mal

Al principio pusimos en la regla 1 que Pixie no podía abrir puertas sin llave y pensamos que con eso ya estaba. Corrimos la tabla y otra vez salieron los mismos 70 tropiezos. ¿Entonces qué pasó? La frase estaba escrita arriba, pero abajo habíamos dejado `return False`. O sea, cada vez que el programa preguntaba «¿descarto esta puerta?», la respuesta era «no».

Cambiamos esa línea para que mirara si la decisión era abrir una puerta y si quedaban cero llaves. Probamos esa regla sola y ahí sí vimos el cambio: en el nivel 3 evitó los 70 tropiezos y Pixie igual encontró el cofre.
