# Glosario · Coordinación BIM MEP y detección de interferencias
Fecha: 2026-11-28 · Autor: investigación asistida por IA para Alertín · Ficha: `fichas/oficio/coordinacion-bim-mep-clash-detection.md`
Convención: [V] verificado en fuente (con fecha) · [I] uso de obra o explicación propia sin fuente escrita verificada. No repite términos ya definidos en otros glosarios (BCF, Topic, Viewpoint, CDE, IFC, IfcGuid, IDS, MVD, PEB, SDI, EAIM, NDI, LOD, modelo federado, interferencia/colisión, plano de pasadas, camisa, shaft).

## Tipos de interferencia
- **Hard clash (interferencia dura)**: un componente penetra físicamente y sin intención a otro; compiten por el mismo volumen. Ej.: tubo de alcantarillado que atraviesa una viga. [V] Tommelein y Gholami, IGLC-20 2012, leído 28-nov-2026.
- **Soft clash / clash de holgura (clearance)**: dos componentes quedan más cerca que una distancia mínima acordada (aislación, soportes, mantención). [V] Tommelein y Gholami 2012.
- **Time clash (interferencia 4D)**: conflicto de espacio que aparece al considerar la secuencia de construcción u operación (andamio, grúa, montaje). [V] Tommelein y Gholami 2012.
- **Soft clash (sentido Navisworks)**: en Navisworks, choque entre componentes en movimiento, solo con Object Animation; no es lo mismo que Clearance. [V] help.autodesk.com, Navisworks 2019, 28-nov-2026.
- **Hard (Conservative)**: prueba de Navisworks igual a Hard más un método de intersección «conservador»; encuentra más casos y más falsos positivos. [V] Autodesk 2019; [I] sobre falsos positivos.
- **Duplicates**: prueba de Navisworks que detecta geometría duplicada (el mismo elemento modelado o referenciado dos veces). [V] Autodesk 2019.
- **Protrusión / perforación (IfcClash)**: protrusión = X entra en Y y se mide la profundidad máxima; perforación = una arista de X entra y sale de Y y se mide el tramo interior. Solo se pueden medir con sólidos cerrados. [V] IfcOpenShell geometry_tree.rst, 28-nov-2026.
- **Clash irrelevante / falso positivo**: interferencia que el software reporta pero no daña el edificio ni su construcción (contacto de modelación, ducto dentro de entretecho previsto). La literatura reporta que la mayoría de los clashes son irrelevantes. [V] Lin y Huang 2019.

## Configuración de pruebas
- **Prueba de clash (clash test / clash set)**: comparación entre dos grupos de elementos (p. ej. estructura contra clima) con un tipo y una tolerancia. [V] IfcClash, Navisworks.
- **Matriz de clash**: tabla de pares de disciplinas con tipo de prueba y tolerancia; en Solibri existe la plantilla SOL/245 «Clash Detection Matrix». [I] práctica; [I] nombre de la regla vía buscador.
- **Tolerancia de clash**: umbral bajo el cual una intersección se ignora. Se mide por profundidad (IfcClash, p. ej. 0,002 m), por volumen de intersección (ejemplo de la API de Solibri, 0,01 m³) o por tamaño de la caja del clash (BIMcollab). No hay valor normativo: se acuerda en el PEB. [V] IfcOpenShell y Solibri API; [I] BIMcollab.
- **Caja del clash (clash box)**: caja alineada a los ejes X, Y, Z que encierra la intersección; BIMcollab Zoom filtra por su lado más corto o más largo, o su volumen. [I] helpcenter.bimcollab.com vía buscador.
- **Block-out (volumen reservado)**: sólido que se modela para reservar espacio de mantención, montaje o tolerancia constructiva y que entra a las pruebas de holgura. [V] Tommelein y Gholami 2012.
- **Agrupación de clashes / smart group**: juntar clashes que son un solo problema (un ducto que cruza 20 vigas). Navisworks agrupa en carpetas; IfcClash agrupa por cercanía con el algoritmo OPTICS. [V] Autodesk 2022; IfcOpenShell.

## Estados y seguimiento
- **Estados de Navisworks**: New (aparece por primera vez), Active (sigue sin resolver), Reviewed (alguien lo revisó), Approved (alguien lo aprobó), Resolved (ya no aparece en la nueva corrida, asignado automáticamente). [V] help.autodesk.com Navisworks 2022, 28-nov-2026.
- **extensions.xml (BCF)**: archivo del proyecto que define las listas permitidas de TopicType, TopicStatus, Priority, Labels, Stage y AssignedTo; el estándar BCF no fija los estados. [V] BCF-XML 3.0 README, 28-nov-2026.
- **ServerAssignedId**: número legible y único por proyecto que asigna el servidor BCF a cada tópico («#212»); el cliente no puede cambiarlo. [V] BCF-XML 3.0 README.
- **Smart Issue**: incidencia de BIMcollab ligada a un clash que revisa sola si el clash sigue existiendo; requiere conexión a BIMcollab Nexus, si no sale como BCF sin seguimiento. [I] helpcenter.bimcollab.com vía buscador (vendedor).

## Proceso
- **Coordinación 3D (uso BIM 6)**: uso del Estándar BIM chileno que planifica entre disciplinas para evitar interferencias e incluye detectarlas en los modelos. [V] Estándar BIM para Proyectos Públicos v1.1, Anexo I p. 84.
- **Clash avoidance (evitar en vez de detectar)**: enfoque que busca que los diseñadores trabajen a la vista de los demás desde el inicio para no generar clashes; Akponeware y Adamu identifican el trabajo aislado como causa principal de clashes MEP. [V] Buildings 7(3):75, 2017, resumen.
- **Coordinación en paralelo / en cascada secuencial**: todas las especialidades coordinan a la vez, o una tras otra empezando por la menos flexible. [I] título de Lee y Kim 2014, resultados no leídos.
- **Jerarquía de desvío**: regla de quién se mueve en un clash MEP: estructura (solo con el calculista) → redes por gravedad → ductos grandes → cañerías a presión → bandejas eléctricas → corrientes débiles. [I] práctica, sin norma chilena.
- **Reunión de coordinación BIM**: reunión periódica con objetivo, participantes, frecuencia y modalidad definidos en el PEB (formulario 10); el ejemplo del Estándar es cada 15 días en diseño. [V] Estándar §5.8.3 y p. 145.
- **Last Designer**: quien termina de definir un sistema, a menudo el subcontratista especialista que detalla para fabricar. [V] Tommelein y Gholami 2012 (término del Last Planner aplicado al diseño).
- **IfcClash**: librería abierta (IfcOpenShell, LGPL-3.0) que detecta intersección, colisión y holgura directo sobre IFC y exporta a BCF o JSON. [V] GitHub IfcOpenShell v0.9.0.
