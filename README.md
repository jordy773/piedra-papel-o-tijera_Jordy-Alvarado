# piedra-papel-o-tijera_Jordy-Alvarado
Este proyecto consiste en el desarrollo de un juego de Piedra, Papel o Tijera utilizando Python. El jugador compite contra la computadora en una partida de tres rondas válidas, con un límite de 10 segundos para realizar cada elección.

El programa permite ingresar y corregir la selección durante el tiempo disponible. Además, controla los empates y los turnos en los que se agota el tiempo. Al finalizar las tres rondas válidas, muestra el marcador y determina quién obtuvo la mayor puntuación.
**Objetivo**

Aplicar los conocimientos de lógica de programación mediante el desarrollo de un juego interactivo que utilice estructuras condicionales, ciclos, variables, funciones y generación de números aleatorios, incorporando también el control del tiempo y la validación de entradas.

**Tecnologías utilizadas**

-Lenguaje de programación: Python 3.

-Editor de código: Visual Studio Code.

-Control de versiones: Git.

-Repositorio: GitHub.

**Bibliotecas utilizadas:**

**random:** genera la elección aleatoria de la computadora.

**time:** permite controlar el tiempo y la cuenta regresiva.

**math:** proporciona funciones matemáticas utilizadas en el programa.

**msvcrt:** permite detectar las teclas ingresadas sin detener el temporizador.

**colorama:** permite mostrar mensajes con diferentes colores en la consola.

**Requisitos del sistema**

**Sistema operativo:** Windows 10 o Windows 11.

-Python 3.x instalado.

-Visual Studio Code o cualquier editor compatible con Python.

-Biblioteca Colorama instalada.

**Instalación**

-Descargar o clonar el repositorio.

-Abrir la carpeta del proyecto en Visual Studio Code.

-Instalar la biblioteca Colorama ejecutando el siguiente comando:

```pip install colorama==0.4.6```

-Ejecutar el archivo principal del juego:

```python main.py```

Nota: El nombre del archivo ejecutado debe coincidir con el archivo principal disponible en el repositorio.

**Reglas del juego**

-El objetivo es completar tres rondas válidas.

-El jugador compite contra la computadora.

-El jugador dispone de un máximo de 10 segundos para realizar su elección.

-La computadora genera su elección cuando el jugador responde o cuando se agota el tiempo.

-El jugador puede corregir su entrada antes de confirmar su selección.

-Piedra vence a tijera.

-Tijera vence a papel.

-Papel vence a piedra.

-Si ambos participantes eligen lo mismo, la ronda termina en empate y no se asignan puntos.

-Cada victoria otorga un punto al participante correspondiente.

-Si se agota el tiempo, el intento no cuenta como ronda válida y se repite.

-Los empates tampoco cuentan como rondas válidas.

-Al completar las tres rondas válidas, gana quien tenga la mayor puntuación. Si ambos tienen los mismos puntos, se declara un empate general.

**Funcionamiento del programa**

-Al iniciar, el programa presenta las opciones disponibles para el jugador y establece una cuenta regresiva de 10 segundos.

-Durante ese tiempo, el sistema comprueba continuamente las teclas ingresadas mediante la biblioteca msvcrt, sin detener el temporizador. También permite corregir la selección antes de finalizar el turno.

-Cuando el jugador confirma su elección o se agota el tiempo, el programa determina el resultado correspondiente. Si la entrada es válida, la computadora realiza una elección aleatoria y se comparan ambas opciones mediante estructuras condicionales.

-El marcador se actualiza de acuerdo con el resultado. Si ocurre un empate o se agota el tiempo, no se incrementa el número de rondas válidas y el juego vuelve a solicitar una elección.

-Finalmente, cuando se completan las tres rondas válidas, el programa muestra los puntos obtenidos por cada participante y anuncia al ganador o el empate general.

**Validaciones y control de errores**

-El programa contempla las siguientes validaciones:

-Control del tiempo: limita cada turno a un máximo de 10 segundos.

-Validación de entradas: comprueba que la selección del jugador corresponda a una opción permitida.

-Corrección de escritura: permite modificar las teclas ingresadas antes de confirmar la selección.

-Control de empates: evita asignar puntos cuando ambos participantes eligen la misma opción.

-Control de rondas: garantiza que se completen tres rondas válidas.

-Tiempo agotado: evita que el programa espere indefinidamente una respuesta del jugador.


**Estructura del proyecto**
```
Piedra-Papel-o-Tijera finalizado/
│
 ├── main.py
Piedra-Papel-o-Tijera/
│
 ├── main.py
├── LICENSE
├── Proyecto Integrador - Piedra, Papel o Tijera.pptx
├── README.md
├──Video demostrativo del funcionamiento del software.mp4
├── diagrama_de_flujo piedra papel orijera.rap
├── explicacion-diagrams de flujo_.mp4
├── explicación_codigo vscode_.mp4
├── explicación_creacion del repositorio github.mp4
```

Nota: los nombres de los archivos y carpetas deben coincidir con los que realmente se encuentren en el repositorio.

**Resultados**

Se desarrolló un juego funcional que integra control de tiempo, captura de entradas por teclado, validación de datos y generación aleatoria de opciones.
Durante las pruebas se comprobó que:

El sistema reconoce las elecciones válidas y actualiza el marcador.

Los empates no modifican la puntuación y permiten repetir el intento.

El temporizador controla el límite de 10 segundos.

Las entradas incorrectas pueden corregirse.

El juego continúa hasta completar las tres rondas válidas.

Al finalizar, se presenta el resultado de la partida.

El proyecto permitió aplicar los fundamentos de programación y comprender cómo interactúan los ciclos, las condiciones y las bibliotecas de Python para desarrollar una aplicación interactiva.

**Limitaciones y mejoras futuras**

El proyecto presenta algunas limitaciones que pueden considerarse para futuras versiones:

Compatibilidad: el uso de msvcrt orienta la ejecución del programa a sistemas Windows.

Estrategia: la computadora realiza elecciones aleatorias y no adapta sus decisiones al comportamiento del jugador.

Almacenamiento: el programa no conserva un historial de partidas ni estadísticas anteriores.

Multijugador: actualmente no permite partidas en línea entre diferentes usuarios.

Como mejoras futuras, se podría ampliar la compatibilidad con otros sistemas operativos, incorporar estadísticas, desarrollar una estrategia para la computadora e implementar un modo multijugador.

**Conclusiones**

El desarrollo de Piedra, Papel o Tijera permitió aplicar los conocimientos adquiridos en la asignatura de Lógica de Programación mediante la creación de un juego interactivo en Python.
Además, permitió comprender la importancia de las estructuras condicionales, los ciclos, las validaciones y el control del tiempo en el desarrollo de programas. La incorporación de bibliotecas como time y msvcrt permitió implementar una interacción más dinámica, evitando que el programa dependa de una espera indefinida para recibir una respuesta.
Finalmente, el proyecto demuestra que los fundamentos de programación pueden utilizarse para desarrollar soluciones interactivas y servir como base para aplicaciones con funcionalidades más avanzadas.

Autor

Jordy Javier Alvarado Sevilla

Proyecto integrador de la asignatura: Lógica de Programación.

Año: 2026.
