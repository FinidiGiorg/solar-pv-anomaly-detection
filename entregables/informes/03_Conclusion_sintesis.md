# Informe para cliente
## Síntesis — ¿Hay que desplazar ingenieros?

**Plantas:** P1 y P2  
**Periodo:** 15 de mayo a 17 de junio de 2020 (34 días)  
**Pregunta de negocio:** ¿Dónde está el problema de producción y hace falta mandar un equipo a campo?

---

## Conclusión (lo que hay que llevarse)

**Sí: visita a P2, no a P1.** El diagnóstico remoto ya acota equipos y horario (10:00–14:00).

La cadena del proceso se cierra así:

| Palanca | Veredicto |
|---|---|
| Irradiación | Suficiente y comparable. P2 recibe un ~4 % más de sol. |
| Sensores térmicos / piranómetro | Coherentes. No mandar a revisar el cielo ni los termómetros. |
| Captación DC (paneles / lado DC del inversor) | **Aquí está el agujero, en P2.** |
| Conversión DC→AC | Sana (~97,7 % en ambas plantas). |
| Calidad de dato | Usable. Huecos de logging aparte; no interpolar. |

P2 genera **un 22 % menos de DC y de AC** que P1 con el mismo número de inversores y más recurso solar. DC y AC caen juntos: no se pierde energía en la conversión.

---

## Ranking de campo (P2)

Prioridad por % de tramos **con sol y DC ≈ 0** (el score del tablero duplica el mismo fenómeno porque el AC se va a cero cuando no hay DC; la eficiencia no discrimina).

| Prioridad | Inversor | Sol y DC≈0 | DC media (con sol) |
|---|---|---|---|
| 1 | `LYwnQax7tkwH5Cb` | 26,2 % | 480 kW |
| 2 | `Et9kgGMDl729KT4` | 25,7 % | 461 kW |
| 3 | `Quc1TzYxW2pYoWX` | 23,5 % | 425 kW (el más bajo de P2) |
| 4 | `rrq4fwE8jgrTyWY` | 22,0 % | 515 kW |
| 5–6 | `81aHJ1q11NBPMrL`, `q49J1IKaHRwDQnt` | ~20 % | segundo anillo |

En P1 solo hay **63** eventos de sol y DC≈0 (frente a **3.758** en P2). No justifica desplazamiento.

---

## Segundo foco (distinto del anterior)

Cuatro inversores de P2 con cobertura **72 %**: `mqwcsP2rE7J0TFp`, `IQ2d7wF4YD8zU1Q`, `xMbIugepa2P7lBB`, `NgDl19wMapZy17u`. Silencio conjunto **21–28 de mayo**. Cuando hay dato, producen **por encima** de la mediana. Es telemetría o paro de esos cuatro, no el patrón crónico de mediodía. Comprobar SCADA. **No interpolar.**

Hay además tramos en los que se van a cero 15–22 inversores a la vez con irradiación alta: preguntar por desconexión de red, consigna o logging que escribe ceros.

---

## Qué no haría

- Mandar a P1 a revisar inversores.
- Revisar piranómetro o termómetros.
- Usar la eficiencia DC→AC como KPI del problema (está sana).
- Rellenar huecos y concluir que P2 está bien.

**Límite:** el dato llega a inversor, no a string ni a módulo. En campo hay que bajar un nivel.

---

## Mensaje listo para comité / dirección

> Hemos recorrido irradiación, plantas, DC, AC y calidad de dato. El sol llega y los sensores meteo son coherentes. Los inversores, cuando tienen corriente continua, la convierten al 97,7 %. El déficit está en P2: con sol, varios equipos entregan DC cero, sobre todo de 10:00 a 14:00. Recomendamos desplazar ingenieros a P2, empezando por LYwnQax7tkwH5Cb, Et9kgGMDl729KT4, Quc1TzYxW2pYoWX y rrq4fwE8jgrTyWY, y revisar aparte el silencio de cuatro equipos del 21 al 28 de mayo. No recomendamos visitar P1.
