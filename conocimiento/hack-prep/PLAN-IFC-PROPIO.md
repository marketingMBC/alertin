# Plan: IFC propio del equipo para la demo de avance contra BIM (propuesta, decide Rodrigo)

El especialista openBIM · 27-nov-2026 · preparación previa declarable el 15-dic. Es el **modelo** de la demo, igual que la maqueta,
y no código de la demo. **No se ha generado nada todavía.**

## 1. Por qué

Licencia (`conocimiento/research/07-licencia-ifc-schependomlaan.md`, revisión legal · Legal, 27-nov): Schependomlaan queda 🟡 para la
demo, 🟡→🔴 para pitch y video y 🔴 para producto. La CC BY la puso el tesista y los dueños solo autorizaron «scientific and
academic purposes».

Datos personales (medido 27-nov con IfcOpenShell, sin copiar los valores):

| Archivo | IfcPerson | Dirección postal ligada a la persona | Autor en cabecera | Organizaciones |
|---|---|---|---|---|
| Schependomlaan `design-model.ifc` | 1 (solo nombre de pila) | **sí** (1 `IfcPostalAddress` con calle y ciudad) | sí (el mismo nombre) | oficina de arquitectura y el proveedor del software |
| bSI Simple-Scene (Structural y Architecture) | 1 (apellido abreviado) | no | vacío | buildingSMART International y el proveedor del plugin |

Ambos traen el nombre de una persona en `IfcOwnerHistory`. Schependomlaan suma además una dirección postal. En pantalla
nunca se muestran. Si se usa cualquiera de los dos, la copia que se sirve en la demo se anonimiza (persona → rol
«Modelador», dirección eliminada) y la modificación se declara, como exige CC BY 4.0 §3(a)(1)(B).

## 2. Alternativas

| | (a) bSI Simple-Scene IFC4 enriquecido | (b) IFC propio del equipo |
|---|---|---|
| Licencia | 🟢 CC BY 4.0 de buildingSMART (dueño), con atribución y aviso de modificación | 🟢 del equipo, sin terceros; sirve para hack, pitch, video y producto |
| Lo que trae | 1 piso, 4 muros, 3 losas, 6 vigas, 2-3 proxies, Qto, 0 clasificación, 0 pilares | lo que diseñemos: 4 pisos, losas, muros, pilares, vigas, bodega |
| Trabajo | apilar pisos, agregar pilares, clasificar y quitar proxies: es remodelar casi todo dentro de un archivo ajeno | 5-7 h con la API de IfcOpenShell |
| Relato ante la CChC | «casita de ejemplo» de 1 piso: no se ve como obra | edificio de 4 pisos de hormigón armado, reconocible para un constructor |
| Riesgo | bajo en licencia, alto en credibilidad | medio-bajo: un modelo «demasiado perfecto» hace que el IDS pase todo (se mitiga, ver paso 6) |

**Recomendación: (b) IFC propio**, con Simple-Scene sin modificar como respaldo de último minuto. Schependomlaan sale
de todo lo público. Solo podría volver para la demo en vivo si llega la confirmación de los dueños.

## 3. Especificación del modelo (b)

- Edificio «Alertín Demo Hack 2026», IFC4 (ADD2 TC1), unidades m, m², m³. Sitio y origen en (0,0,0) sin georreferencia:
  es ficticio y así se declara.
- Grilla de 3 × 2 vanos de 6 m (18 × 12 m en planta) y 4 pisos de 2,7 m entre losas (`IfcBuildingStorey` P1-P4) más techo.
- Por piso: 12 pilares de 0,40 × 0,40 (H30), losa de 0,18 m dividida en **4 paños** como 4 `IfcSlab` (así cada
  paño tiene GUID propio y el avance parcial deja de depender de dividir un GUID), 4 muros perimetrales de HA de
  0,20 m (H25) con 2 vanos de ventana en los muros largos, y vigas de borde de 0,25 × 0,50. Eso da del orden de
  12 + 4 + 4 + 10 = 30 elementos por piso y unos 120 en total.
- Bodega: `IfcSpace` LongName «Bodega», 3 × 2 m en el piso 1, agregada al piso, con `Qto_SpaceBaseQuantities.NetFloorArea`.
- Material `IfcMaterial` con nombre «H30 hormigón armado» o «H25 hormigón armado» (grados según NCh 170; los nombres son
  ilustrativos y no son un diseño estructural).
- Clasificación `IfcClassification` «Alertín Itemizado Demo 2026» con referencias 3.1 Losa HA, 3.2 Pilar HA, 3.3 Viga HA y
  3.4 Muro HA. Sistema propio para no depender de la licencia de Uniclass u OmniClass.
- Qto: `Qto_*BaseQuantities` calculados con `ifc5d` 0.9.0 (calculadora de cantidades de IfcOpenShell) sobre la
  geometría. Se contrastan contra el cálculo a mano (paño 9 × 6 × 0,18 = 9,72 m³) antes de congelar.
- `IfcOwnerHistory`: organización «Equipo Alertín», persona = rol «Modelador», sin nombre ni correo.
- Sin `Alertin_ControlAvance` (P8 parte en 0 de M; lo escribe Alertín en vivo).

## 4. Pasos (5-7 h, una persona)

1. (15 min) `pip install ifc5d==0.9.0` en `~/.venvs/openbim`. Carpeta nueva `hack-prep/ifc/alertin-propio/`.
2. (2-3 h) Script generador con `ifcopenshell.api` (root, aggregate, spatial, geometry, material, classification,
   pset). Es una herramienta de preparación: vive en `hack-prep/tools/` y se declara junto al modelo.
3. (45 min) Qto con `ifc5d` y verificación a mano de un elemento por clase.
4. (30 min) Revisión visual en Blender (instalado; Bonsai no está instalado y es opcional) o en un visor IFC
   gratuito: pisos, paños, vanos y bodega en su lugar.
5. (30 min) Correr `ids/avance-propio.ids` (valida contra el XSD, verificado 27-nov) con `validar_ids.py`.
   Lo esperado es P1-P7 en M de M y P8 en 0 de M. Además, `ids-tool audit` si está disponible.
6. (30 min) **Defectos sembrados y declarados**, para que el IDS muestre N de M con sentido: una copia
   `alertin-propio-con-defectos.ifc` con 2 pilares sin Qto, 1 paño sin clasificación y 1 proxy. Se rotulan en pantalla
   como «defectos puestos a propósito».
7. (30 min) Rehacer `mapeo.csv` (v3), generar el BCF 3.0 de ejemplo sobre un GUID nuevo y probarlo en un visor externo.
8. (15 min) Calcular SHA-256 del IFC, el IDS y el CSV, y escribir la línea en la declaración del 15-dic.

Riesgo: medio-bajo. El paso que puede alargarse es la geometría de los vanos (`IfcOpeningElement` + `IfcRelVoidsElement`)
y que `ifc5d` descuente bien los vanos. Plan B: muros sin vanos. Se pierde el ejemplo neto contra bruto, pero no la demo.

## 5. Cambios en `mapeo.csv` si se aprueba (b)

- Todos los `global_id` cambian (GUID nuevos del modelo propio) y el hash del IFC también. El CSV pasa a v3.
- `nlsfb` pasa a `partida_codigo` (sistema «Alertín Itemizado Demo 2026»).
- Losas: **1 paño = 1 `IfcSlab` = 1 GUID**. Se eliminan las columnas `pano`/`panos_total` y el avance parcial se mide por partida y piso.
- Se suman **pilares** (partida 3.2 en m³) como ID de marcador por pilar visible en la maqueta (hay que decidir con el equipo de hardware cuántos se
  marcan; propuesta: 4 por piso visible).
- Muros de HA en m³ (`Qto_WallBaseQuantities.NetVolume`) y, si se quiere, moldaje en m² desde `NetSideArea` × 2.
  La albañilería en m² desaparece porque el edificio es de HA.
- La bodega mantiene los IDs 40-47, pero apunta al GUID del nuevo `IfcSpace` «Bodega».
- Los precios FICTICIOS se mantienen para la losa (CLP 180.000/m³) y se agregan pilar, viga y muro de HA, también ficticios y rotulados.
