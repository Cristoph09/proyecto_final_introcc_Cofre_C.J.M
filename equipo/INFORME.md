# Informe del equipo · El cofre

Juan Camilo Cano y Mariana Giraldo

## 1. El mundo

La idea es ayudar a Pixie a llegar al cofre. Cualquier llave sirve para cualquier puerta, pero se gasta al abrirla. Entonces sí importa cuál abrimos primero, porque podemos gastar la única llave que tenemos en un cuarto que no nos ayuda.

El estado guarda cuáles puertas abrimos, en qué orden y si ya recogimos el cofre. Una decisión es lo que hacemos desde ahí. Por ejemplo, en el nivel 1 podemos empezar por C o por D. Si abrimos C, luego A y después B, el cofre queda al alcance. Recogerlo es otra decisión y para eso ya no hace falta una llave.

## 2. El árbol a mano

![Primeras ramas del árbol del nivel 1](arbol_nivel1.jpeg)

Arriba está el punto de partida. De ahí salen dos ramas porque tenemos dos puertas para elegir. La foto muestra el comienzo del árbol. Para contar lo que pasa más abajo, seguimos la traza completa del nivel 1.

Sin contar la raíz, salen **7 nodos aceptados**. Coinciden con los **7 pasos** de la generación 2. También salen **7 intentos rechazados**, que en el dibujo se marcan con una equis. Aunque el cofre se alcanza en cuatro decisiones, el programa da siete pasos porque también explora las otras ramas.

## 3. Las reglas

**Regla 1.** Si no tengo llaves y quiero abrir una puerta, entonces esa decisión no lleva a ninguna solución.

La idea es sencilla. Puede haber una llave justo detrás de la puerta, pero ¿cómo la vamos a recoger si primero tenemos que abrir? Con el cofre es distinto: si ya lo tenemos al lado, lo podemos recoger con cero llaves. Probamos esta regla sola en el nivel 3. Hizo 70 podas y nos ahorró los 70 tropiezos. Los pasos siguieron en 40 porque intentar abrir sin llave ya contaba como tropiezo.

**Regla 2.** Si al abrir una puerta te quedarían menos llaves en total que puertas por abrir hasta el cofre, entonces esa decisión no lleva a ninguna solución.

Acá nos preguntamos algo más: «Listo, podemos abrir esta puerta, pero ¿con qué abrimos las que siguen?». Por ejemplo, en el nivel 2 podemos gastar la llave en F. Si lo hacemos, nos quedan cero en la mano y tres en el piso. Hasta el cofre faltan por lo menos cuatro puertas. Así recojamos las tres llaves, nos falta una. Por eso descartamos F de una vez. Si la cuenta da justo, sí probamos. En el nivel 3 esta regla sola hizo 9 podas y nos ahorró 33 pasos y 70 tropiezos.

## 4. La tabla

La 1 es «a ciegas», la 2 es «con hilo» y a la 3 le pusimos «la que cuenta».

| Nivel | Generación | Soluciones | Pasos | Tropiezos | Deducciones | Podas |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 48 | 14 | 0 | 0 |
| 1 | 2 | 1 | 7 | 7 | 0 | 0 |
| 1 | 3 | 1 | 4 | 0 | 0 | 4 |
| 2 | 1 | 1 | 1723 | 659 | 0 | 0 |
| 2 | 2 | 1 | 19 | 37 | 0 | 0 |
| 2 | 3 | 1 | 5 | 0 | 0 | 12 |
| 3 | 1 | 1 | 4219 | 1591 | 0 | 0 |
| 3 | 2 | 1 | 40 | 70 | 0 | 0 |
| 3 | 3 | 1 | 7 | 0 | 0 | 9 |
| 4 | 1 | 1 | 20370 | 7346 | 0 | 0 |
| 4 | 2 | 1 | 96 | 224 | 0 | 0 |
| 4 | 3 | 1 | 7 | 0 | 0 | 16 |

Las tres encontraron una solución en cada nivel. En el nivel 3 se ve fácil la diferencia: con la 2 dimos 40 pasos y nos tropezamos 70 veces. Con la 3 llegamos a la misma solución en 7 pasos y con cero tropiezos. ¿Cómo alcanzó con 9 podas? Al descartar una puerta también nos ahorramos todos los intentos que venían por ese lado.

## 5. Lo que salió mal

Al principio escribimos en la regla 1 que Pixie no podía abrir puertas sin llaves, pero debajo seguía diciendo **return False**. Ahí estaba el problema: la frase explicaba nuestra idea, pero el programa siempre respondía «deja que lo intente». Por eso en la primera tabla la generación 3 tenía los mismos 70 tropiezos que la 2 en el nivel 3. Cambiamos ese retorno para que comprobara dos cosas: que Pixie quisiera abrir una puerta y que tuviera cero llaves. Al probar la regla sola, vimos que evitaba esos 70 tropiezos y seguía encontrando el cofre.
