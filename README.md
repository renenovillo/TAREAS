# Piedra, papel o tijera

**Proyecto Integrador · Lógica de Programación · Universidad Internacional del Ecuador (UIDE)**

|||
|-|-|
|**Docente**|Ing. Mónica Salazar|
|**Integrantes**|René Novillo Morales|
|||
|**Video de la demostración**|**https://drive.google.com/file/d/1fUv1oplVCqb-mEfwLTfpaXhPZ8KexSb2/view?usp=sharing**|

## Contenido del repositorio

```
TAREAS/
├── piedra\\\_papel\\\_tijera.py     Código completo del juego
├── Cronograma.xlsx            Cronograma de las semanas 1 a 8
├── README.md                  Este documento
└── diagramas/
    ├── casos\\\_de\\\_uso.png       Diagrama de casos de uso
    ├── flujo.png              Diagrama de flujo
    ├── c4\\\_contexto.png        Arquitectura: diagrama C4 de contexto
    └── c4\\\_componentes.png     Arquitectura: componentes del sistema
```

## 1\. Introducción

Este proyecto integra lo aprendido en Lógica de Programación en un programa completo: el clásico juego **Piedra, papel o tijera** en consola, escrito en Python. El jugador se enfrenta a la computadora durante las rondas que elija, ve el marcador después de cada ronda y, al final, el programa anuncia quién ganó la partida y pregunta si quiere jugar otra vez.

El juego es sencillo a propósito. Así el foco está en la lógica del programa: tomar decisiones con condicionales, repetir acciones con ciclos, validar lo que escribe el usuario, guardar datos en estructuras y dividir el código en funciones.

## 2\. Descripción del problema

Un programa que interactúa con personas recibe datos imprevisibles: alguien puede escribir "Piedra" con mayúscula, dejar espacios, escribir una letra donde se espera un número o un 0 donde se espera un número positivo. Un programa mal pensado se cae o da resultados incorrectos.

El problema es construir un juego que:

1. Siga las reglas correctamente en todas las combinaciones posibles (9 en total).
2. Funcione durante un número de rondas que decide el jugador.
3. No se caiga ante entradas inválidas y vuelva a preguntar.
4. Lleve el marcador, declare un ganador final (o un empate) y permita volver a jugar.

## 3\. Objetivo del sistema

**Objetivo general.** Desarrollar un juego de Piedra, papel o tijera en Python que aplique estructuras lógicas (condicionales y ciclos), estructuras de datos y funciones, con una organización clara y control de versiones en GitHub.

**Objetivos específicos.**

* Aplicar condicionales (`if / elif / else`) para determinar el ganador de cada ronda.
* Aplicar ciclos (`while`) para repetir rondas, validar datos y permitir jugar de nuevo.
* Usar una tupla, un diccionario y funciones para organizar los datos y el código.
* Documentar el diseño con diagramas de funcionalidad y de arquitectura.
* Versionar el código y los diagramas en GitHub.

## 4\. Descripción de las funcionalidades

|Funcionalidad|Qué hace|
|-|-|
|Elegir rondas|Pide un número entero mayor que 0. Si escribe texto, un decimal, 0 o un negativo, muestra el error y vuelve a preguntar.|
|Elegir jugada|Acepta `piedra`, `papel` o `tijera`, sin importar mayúsculas ni espacios. Cualquier otra cosa vuelve a preguntar.|
|Jugada de la computadora|Elige al azar entre las tres opciones con `random.choice`.|
|Reglas|Determina si la ronda la gana el jugador, la computadora o es empate.|
|Marcador|Muestra puntos del jugador, de la computadora y empates después de cada ronda.|
|Ganador final|Al terminar las rondas compara los puntos y anuncia al ganador o el empate.|
|Jugar de nuevo|Pregunta `s/n`; si responde `s`, empieza otra partida; si responde `n`, se despide.|

### Cómo ejecutarlo

Requiere Python 3.8 o superior.

```
python piedra\\\_papel\\\_tijera.py
```

### Ejemplo de una partida

```
=== PIEDRA, PAPEL O TIJERA ===
Cuantas rondas quieres jugar? 2

--- Ronda 1 de 2 ---
Elige piedra, papel o tijera: Papel
Tu jugada: papel | Computadora: piedra
Ganaste la ronda
Marcador -> Tu: 1 | Computadora: 0 | Empates: 0
...
===== RESULTADO FINAL =====
Felicidades, ganaste la partida!

Quieres jugar de nuevo? (s/n): n
Gracias por jugar. Hasta pronto!
```

## 5\. Relación con los contenidos del curso

|Contenido del curso|Dónde se aplica en el proyecto|
|-|-|
|Variables, tipos de datos, entrada y salida|`input()`, `print()`, conversión con `int()`, contadores de puntos.|
|Condicionales|`if / elif / else` en `resultado\\\_ronda`, `mostrar\\\_ganador\\\_final` y en las validaciones.|
|Ciclos|`while` para las rondas, para volver a preguntar ante un error y para «jugar de nuevo».|
|Estructuras de datos|`OPCIONES` es una **tupla** (no cambia); `GANA\\\_A` es un **diccionario** (cada jugada y a quién le gana).|
|Funciones|`pedir\\\_rondas`, `pedir\\\_jugada`, `pedir\\\_si\\\_no`, `jugada\\\_cpu`, `resultado\\\_ronda`, `jugar\\\_partida`, `mostrar\\\_ganador\\\_final` y `main`.|
|Manejo de errores|`try / except ValueError` al convertir el número de rondas.|
|Diagramas y diseño|Diagrama de casos de uso, de flujo y arquitectura C4 (carpeta `diagramas`).|
|Control de versiones|Este repositorio de GitHub con el historial de cambios.|

## 6\. Diseño del sistema

### Diagrama de casos de uso

!\[Casos de uso](diagramas/casos\_de\_uso.png)

### Diagrama de flujo

!\[Diagrama de flujo](diagramas/flujo.png)

### Arquitectura: C4 de contexto

!\[C4 contexto](diagramas/c4\_contexto.png)

### Arquitectura: componentes

!\[C4 componentes](diagramas/c4\_componentes.png)

## 7\. Cronograma

El cronograma de las semanas 1 a 8, con las actividades y el avance del software de cada semana, está en [`Cronograma.xlsx`](Cronograma.xlsx).

## 8\. Reflexión: impacto de la tecnología en la sociedad

Piedra, papel o tijera es un juego que desarrollarlo me dejó ideas aplicables a software mucho más serio. La primera es que un programa lo usan personas reales que se equivocan: validar los datos no es un detalle, es lo que separa una herramienta confiable de una que falla. La segunda es la justicia de las reglas: la computadora elige al azar, sin ventaja ni trampa, y el resultado puede explicarse con el código. Cuando el software decide cosas importantes, como un crédito, una selección o un diagnóstico, esa transparencia es la base de la confianza de la sociedad en la tecnología.



El impacto de este proyecto es pequeño y positivo: es una forma de entretenimiento sin datos personales ni conexión a internet, y sirve como práctica de la lógica que sostiene sistemas mayores. Aun así, me deja una responsabilidad: quien programa decide qué errores se toleran, qué datos se piden y cómo se tratan, y esas decisiones afectan a las personas que usan el sistema.9.



Referencias

* Python Software Foundation. (s. f.). *Documentación de Python 3 en español*. https://docs.python.org/es/3/

