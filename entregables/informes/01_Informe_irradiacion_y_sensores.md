# Informe para cliente  
## Irradiación, temperatura de placas y fiabilidad de sensores

**Plantas:** P1 y P2  
**Periodo analizado:** 15 de mayo a 17 de junio de 2020 (34 días)  
**Pregunta de negocio:** ¿El comportamiento anómalo se explica porque no llega sol, o porque los sensores de temperatura mienten?

---

## Conclusión (lo que hay que llevarse)

**No.** El problema de producción **no viene del cielo ni de los termómetros**.

1. A las dos plantas les llega una cantidad de sol **muy parecida** y con un ciclo diario normal (de noche cero, pico al mediodía).
2. Los sensores de temperatura **funcionan**: las placas se calientan con el sol y se enfrían más que el aire cuando no hay rayos. Eso es física de un panel real, no un aparato estropeado.
3. Hay que buscar el fallo **más abajo en el proceso**: paneles/inversores (generación DC y conversión a AC), no en meteorología ni en instrumentación térmica.

**Recomendación inmediata:** no desplazar un equipo de campo a “revisar el piranómetro o el termómetro”. Sí tiene sentido, en el siguiente bloque de análisis, acotar inversores concretos.

---

## Insight 1 — El recurso solar es suficiente y comparable entre plantas

Las dos plantas reciben, de media, el mismo orden de irradiación diaria:

| Planta | Irradiación diaria media | Día más bajo | Día más alto |
|---|---|---|---|
| P1 | 21,4 | 15,3 (18-may) | 27,2 |
| P2 | 22,3 | 11,3 (11-jun) | 28,6 |

- P2 recibe un **~5% más** de sol que P1, de media. La diferencia es pequeña y **no explica** un fallo operativo grave en una planta respecto a la otra.
- El perfil horario es el de un día solar típico: **sol entre las 6:00 y las 18:00**, máximo a las **12:00**, y **cero de noche** en ambas plantas. Un sensor de irradiación clavado o loco no se comporta así.
- Hay días nublados o de menos sol (sobre todo **11 y 12 de junio** en las dos plantas, y el **17 de junio** en P2). Son variaciones de clima, no un fallo de planta: coinciden en las dos ubicaciones.

**Qué significa para el cliente:** si una planta genera menos electricidad que la otra en un día de sol normal, la causa no es “le llega menos sol”.

---

## Insight 2 — Los termómetros son fiables (se puede descartar un sensor roto)

Un termómetro estropeado, clavado o descalibrado **no puede** hacer todas estas cosas a la vez. Los de P1 y P2 sí las hacen:

| Comprobación | P1 | P2 | Lectura para el cliente |
|---|---|---|---|
| Valores imposibles o huecos en temperatura | Ninguno | Ninguno | El dato existe y está en rango realista (aire ~20–39 °C; placa hasta ~66 °C) |
| La placa sigue al sol más que el aire | Correlación 0,96 frente a 0,72 | 0,95 frente a 0,67 | El sensor del módulo “ve” el sol; no está copiando al del aire ni generando ruido |
| Con sol, la placa está más caliente que el aire | **+13,6 °C** | **+11,4 °C** | Es exactamente lo que hace un panel: absorbe rayos y se calienta |
| Sin sol, la placa está más fría que el aire | **−1,7 °C** | **−1,2 °C** | También es normal: de noche la placa pierde calor hacia el cielo, más que el aire |
| ¿El sol explica la temperatura de la placa, más allá del aire? | El ajuste pasa de **73% a 98%** | De **72% a 98%** | Casi toda la temperatura de la placa es “aire + sol”. No queda un residuo raro de sensor |

**Veredicto:** sensores de temperatura **coherentes** en P1 y P2.  
No hay base para decir “el dato de temperatura está mal y por eso vemos anomalías”.

---

## Insight 3 — Las placas tienen “memoria de calor” (y eso confirma que el sensor del módulo es real)

Lo que se observa no es un capricho del dato. Es el comportamiento de un objeto que **acumula calor**:

- La temperatura de la placa **no es la del aire**. Con sol se pone unos **11–14 °C por encima**. Ese calor extra lo ponen los rayos, no el ambiente.
- Cuando deja de haber sol, la placa **baja más que el aire** (1–2 °C por debajo). No se “apaga” al mismo ritmo que el termómetro ambiente.
- La placa reacciona al sol con un **retraso de unos 15 minutos** (un intervalo de medición). No es instantánea: tarda en calentarse y en enfriarse.
- El calor se vacía con una inercia de **unos 19 minutos**. Por la tarde, a igual sol, la placa sigue un poco más caliente que por la mañana: le queda calor acumulado.

**Por qué importa:** si el sensor del módulo estuviera roto, veríamos una línea plana, un valor clavado, o una temperatura idéntica a la del aire a todas horas. Vemos lo contrario: un ciclo de carga y descarga de calor ligadísimo al sol.

En lenguaje llano: **las placas se comportan como una sartén al sol**. Se calientan más que el patio, y cuando se pone el sol se enfrían antes que el patio. Los sensores están contando esa historia de forma consistente.

---

## Insight 4 — Lo que sí hay que vigilar (y no es el termómetro)

Hay **huecos de registro** en el sensor meteorológico de P1, concentrados en tres días:

- 20 de mayo (faltan 20 de 96 tramos)
- 21 de mayo (faltan 31)
- 29 de mayo (faltan 25)

P2 casi no pierde tramos (cobertura ~96/96).

Estos huecos **no invalidan** la conclusión de los termómetros, pero sí aconsejan no usar esos tres días de P1 para comparar producción “minuto a minuto” sin tenerlo en cuenta. Encajan con lo ya visto en calidad de datos: pérdida de tramos, no un sensor de temperatura inventando valores.

---

## Qué queda fuera de este informe

Este documento cubre **solo el primer bloque** (irradiación y temperaturas). Aún no responde “qué inversor falla” ni “si hay que mandar ingenieros a cambiar equipos”.

Lo que este bloque **sí cierra**:

- Hipótesis “no llega sol” → **descartada**
- Hipótesis “el sensor de temperatura no funciona” → **descartada**
- Hipótesis “P1 y P2 viven climas radicalmente distintos” → **descartada** (sol parecido; P2 un poco más cálida en aire)

Lo que hay que abrir a continuación:

- Generación DC (¿los paneles convierten bien el sol en corriente?)
- Generación AC y eficiencia de inversores (¿se pierde energía en la conversión?)
- Medidores de potencia (¿el fallo es de producción o de medición eléctrica?)

---

## Mensaje listo para comité / dirección

> Hemos analizado 34 días de sensores en las dos plantas. El sol llega de forma similar y con un ciclo diario normal. Las placas se calientan con la irradiación y se enfrían por debajo del aire cuando no hay sol; eso solo lo hace un panel real medido por un termómetro que funciona. El comportamiento anómalo **no se explica por meteorología ni por sensores de temperatura**. El siguiente paso es localizar el problema en paneles o inversores, no desplazar un equipo a revisar el cielo ni los termómetros.
