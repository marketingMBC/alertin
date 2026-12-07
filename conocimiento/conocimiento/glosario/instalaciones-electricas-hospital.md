# Glosario · Instalaciones eléctricas en hospitales chilenos
Fecha: 2026-11-27 · Autor: investigación asistida por IA para Alertín · Ficha: `fichas/proyectos/instalaciones-electricas-hospital.md`
Convención: [V] verificado en fuente (con fecha, en la ficha) · [I] uso de obra sin fuente escrita verificada.

- **RIC N.º 11**: Pliego Técnico Normativo de la SEC «Instalaciones especiales»; su sección 3 «Centros asistenciales» es la norma eléctrica de hospitales, clínicas y consultorios. Dictado por Res. Ex. SEC 33.877/2020 bajo el DS 8/2019. [V] RIC 11 §2-3.
- **Centro asistencial / recinto asistencial**: todo inmueble donde se presta atención médica; para el DS 8 (art. 3 a) es siempre «lugar de reunión de personas». [V] DS 8 art. 3; RIC 11 §3.4.3.
- **Grupo 0 / 1 / 2**: clasificación de consumos por tolerancia a cortes: 0 hasta 15 min, 1 hasta 15 s, 2 sin interrupción. En el RIC 11 también nombra recintos (grupo 2 = pabellones, UCI, partos, etc.). [V] RIC 08 §7.1; RIC 11 §3.4.4.
- **Área del paciente**: volumen donde puede haber contacto entre el paciente y partes del sistema, o con personas que las tocan. [V] RIC 11 §3.3.6 y anexo 11.3.1.
- **Sistema médico IT (red IT aislada)**: esquema de conexión a tierra con el neutro aislado, alimentado por transformador de aislación, que no corta con la primera falla a tierra; obligatorio para soporte vital y equipos en el área del paciente de recintos grupo 2. [V] RIC 11 §3.6.4.1 y §3.8.3.
- **Transformador de aislación de uso médico**: transformador monofásico de 0,5-10 kVA, secundario ≤ 250 V, sin condensadores, fuga ≤ 0,5 mA en vacío, que alimenta la red IT de un pabellón o grupo de recintos. [V] RIC 11 §3.9.1; IEC 61558-2-15 (no leída).
- **Monitor de aislamiento / vigilante de aislamiento**: equipo que mide continuamente la resistencia de aislamiento de la red IT y alarma bajo 50 kΩ (luz amarilla y sonido). En obra se le dice «el LIM» por una marca [I]. [V] RIC 11 §3.8.3.2.
- **Panel repetidor de alarmas**: tablero en el pabellón o estación de enfermería con luz verde, amarilla, alarma acústica silenciable y botón de prueba del monitor. [V] RIC 11 §3.8.3.2 f); nombre de uso [I].
- **Conexión equipotencial suplementaria**: unión de todas las partes conductoras del área del paciente (tierras, partes metálicas, mesa de quirófano, piso conductivo, pantalla del transformador) a una barra, con ≤ 0,2 Ω y conductor ≥ 4 mm² en grupo 2. [V] RIC 11 §3.8.4.
- **Barra equipotencial (BEP)**: barra dentro o cerca del recinto médico, y otra en cada tablero, donde llegan los conductores equipotenciales; conexiones visibles y desconectables una a una. [V] RIC 11 §3.8.4.3; sigla [I].
- **Zona peligrosa del pabellón**: volumen desde el piso hasta 1,20 m donde se usan anestésicos combustibles; lo eléctrico dentro cumple el RIC 12 de ambientes explosivos. [V] RIC 11 §3.6.4.2.
- **Piso conductivo / antiestático**: pavimento de pabellón que disipa cargas electrostáticas; su resistencia de aislamiento se mide antes de la puesta en marcha. [V] RIC 11 §3.10.3.6; RIC 19 §7.5.
- **Grupo electrógeno (GE)**: motor de combustión con generador para respaldo; con transferencia automática para grupos 1 y 2 y estanque ≥ 120 min a plena carga; MINSAL pide 72 h en hospitales de alta complejidad. [V] RIC 08 §8.8; MINSAL 2017 §6.6.1.
- **Tablero de transferencia (TTA)**: tablero que conmuta automáticamente red ↔ emergencia; detecta falla bajo 0,6 Un por ≥ 0,5 s y vuelve sobre 0,85 Un. [V] RIC 08 §8.14 y §8.8.1; sigla TTA [I].
- **UPS (unidad de potencia sin interrupción)**: fuente con baterías e inversor para consumos que no toleran corte, con autonomía hasta que entre el grupo electrógeno; IEC 62040. [V] RIC 08 §8.11.
- **Alumbrado de reemplazo**: alumbrado de emergencia que permite seguir trabajando; en pabellones, UCI, partos y urgencias, igual iluminancia que el normal por 2 h; en hospitalización ≥ 5 lux por 2 h. [V] RIC 08 §9.1-9.2.
- **Selectividad**: coordinación de protecciones para que una falla en un circuito final no dispare aguas arriba; en hospitales se verifica por cálculo en la puesta en marcha. [V] RIC 11 §3.4.2.6 y §3.11.2.1 f).
- **Instalador coordinador**: instalador eléctrico de la clase de la instalación total que responde ante la SEC por el conjunto cuando varias especialidades cuelgan de un mismo empalme. [V] RIC 19 §9.2.3-9.2.5.
- **Verificación inicial**: revisión documental, inspección, pruebas y ensayos por tablero, con informe fotográfico, antes de declarar la instalación. [V] RIC 19 §8.1.
- **Verificación de tercera parte**: verificación independiente que debe acompañar la comunicación a la SEC según DS 8 art. 18-19; su procedimiento lo define la SEC (estado de implementación no verificado). [V] DS 8 art. 18-19; RIC 19 §8.3.
- **Libro de mantenimiento del quirófano**: registro por pabellón de los controles eléctricos, con resultados, fechas, firma del técnico y anomalías. [V] RIC 11 §3.10.2.
- **NTB (Norma Técnica Básica)**: requisitos de autorización sanitaria de la SEREMI (anexos del DS 58/2008 MINSAL); para quirófano pide 2 enchufes de 16 A y 10 de 10 A. [V] NTB atención cerrada.
- **NCh 3359**: norma chilena de edificaciones estratégicas y de servicio comunitario (2015) que MINSAL usa para exigir 72 h de autonomía eléctrica en hospitales. No leída. [V vía MINSAL 2017; contenido I].
