# Glosario · Programación y control de obra (curva S, ruta crítica, valor ganado)
Fecha: 2026-11-27 · Autor: investigación asistida por IA para Alertín · Ficha: `fichas/oficio/curva-s-programacion-financiera.md`
Convención: [V] verificado en fuente (con fecha) · [I] uso de obra en Chile sin fuente escrita verificada. No repite términos ya definidos en otros glosarios (carta Gantt, ruta crítica, camino crítico, curva S, línea base, avance físico/financiero, programación financiera, reprogramación financiera, presupuesto compensado, SPI, valor ganado, FTO).

## Programa
- **programa oficial (MOP)**: programa de tipo ruta crítica, con ítem, cantidades, camino crítico y holguras, que el contratista somete al inspector fiscal dentro de 30 días desde la adjudicación; invariable salvo resolución. DS 75 art. 139 [V, LeyChile, 27-nov-2026].
- **programa de trabajo actualizado**: el que el contratista entrega según el avance efectivo, con la periodicidad del inspector fiscal, para recuperar atrasos; no reemplaza al oficial. DS 75 art. 139 [V].
- **programa mensual de inversiones**: necesidad de fondos por mes según el programa de trabajo, en % del valor de la propuesta; va en la oferta MOP. DS 75 art. 76 letra f [V].
- **cronograma de plazos contractuales**: hitos y plazos del contrato exigidos en la oferta SERVIU junto con la carta Gantt y la programación financiera. DS 236 art. 31 n.º 1.4 [V].
- **CPM (método de la ruta crítica)**: cálculo del camino de duración máxima en una red de actividades con precedencias; Kelley y Walker, 1959. DOI 10.1145/1460299.1460318 [V metadatos].
- **holgura total**: lo que una actividad puede atrasarse sin mover el término de la obra; las críticas tienen la mínima. GAO-16-89G BP 7 [V].
- **holgura libre**: lo que una actividad puede atrasarse sin mover a ninguna sucesora. GAO-16-89G BP 3 [V].
- **holgura negativa**: la obra ya no llega a una fecha impuesta; sale de restricciones de fecha o de cambios de secuencia. GAO-16-89G BP 7 [V].
- **actividad casi crítica**: la que tiene holgura total cercana a la del camino crítico. GAO-16-89G [V].
- **restricción dura de fecha**: «no comenzar después de», «terminar en», etc. (SNLT, FNLT, MSON, MFON); fija la fecha y vuelve crítica la actividad. GAO-16-89G BP 2 [V].
- **nivelación de recursos**: correr actividades con holgura para alisar los peaks de cuadrillas o equipos. GAO-16-89G BP 3 [V].
- **re-línea base (rebaseline)**: reemplazar la línea base cuando ya no sirve para medir; borra las variaciones históricas y debería ser rara. GAO-16-89G BP 10 [V].
- **BEI (índice de ejecución de la línea base)**: actividades terminadas ÷ actividades que debían estar terminadas al corte. GAO-16-89G [V].
- **EDT / WBS**: estructura de desglose del trabajo; en obra chilena suele calzar con capítulos y partidas del itemizado [I].

## Valor ganado
- **PV (BCWS)**: valor planificado; presupuesto del trabajo programado a la fecha. GAO-20-195G [V].
- **EV (BCWP)**: valor ganado; presupuesto del trabajo realmente ejecutado. GAO-20-195G [V].
- **AC (ACWP)**: costo real del trabajo ejecutado; para la constructora sale del ERP, para el mandante son los EP pagados [V definición GAO; aplicación chilena I].
- **BAC**: presupuesto total a término. GAO-20-195G [V].
- **SV / CV**: variación de plazo (EV − PV) y de costo (EV − AC). GAO-20-195G [V].
- **CPI**: índice de desempeño de costo, EV/AC; < 1 = sobrecosto. GAO-20-195G tabla 23 [V].
- **EAC**: estimación a término, AC + (BAC − EV)/índice de eficiencia (CPI, SPI, CPI × SPI o promedios). GAO-20-195G p. 264 [V].
- **ETC**: costo estimado para terminar, EAC − AC [I, por definición].
- **VAC**: variación a término, BAC − EAC [I, por definición].
- **TCPI**: eficiencia que falta lograr en lo que queda, (BAC − EV)/(EAC − AC); si supera al CPI en más de 5 puntos, la EAC es optimista. GAO-20-195G p. 257-258 [V].
- **earned schedule (ES) / SPI(t)**: tiempo en que la línea base preveía el EV actual; SPI(t) = ES ÷ tiempo transcurrido; no converge a 1 al final como el SPI en pesos. Lipke et al. 2009 [V metadatos].
- **método 0/100, 50/50**: forma de ganar valor por hitos fijos; solo en paquetes de 1 a 2 períodos. GAO-20-195G tabla 21 [V].
- **hitos ponderados**: el paquete se divide en hitos observables con peso; al menos un hito por período. GAO-20-195G tabla 21 [V].
- **medición física**: EV por unidades ejecutadas (m³ de hormigón, ml de cable); el método natural en partidas del itemizado. GAO-20-195G tabla 21 [V].
- **EIA-748**: norma de 32 guías para sistemas de gestión de valor ganado; versión D de enero de 2019. Citada en GAO-20-195G [V metadatos].

## Obra chilena y BIM
- **avance ponderado**: % de avance de cada partida multiplicado por su peso en el presupuesto, sumado [I].
- **atraso del 30 %**: umbral de atraso injustificado respecto del programa que habilita término anticipado en MOP (DS 75 art. 161) y SERVIU (DS 236 art. 82) [V].
- **sobrefacturación (EP adelantado)**: EP acumulado mayor que el valor ganado medido; lo contrario es obra ejecutada sin cobrar [I].
- **curva de caja de obra**: costo acumulado contra ingreso acumulado (EP pagados, anticipo, retenciones); la diferencia es el capital de trabajo que pone la constructora [I].
- **XER**: formato de exportación de Primavera P6 [I].
- **IfcWorkSchedule**: programa dentro del modelo IFC, de tipo BASELINE, PLANNED o ACTUAL. buildingSMART IFC 4.3 [V].
- **IfcTaskTime**: fechas de una tarea en IFC, con EarlyStart, LateFinish, TotalFloat, FreeFloat, IsCritical, ActualStart y Completion. buildingSMART IFC 4.3 [V].
