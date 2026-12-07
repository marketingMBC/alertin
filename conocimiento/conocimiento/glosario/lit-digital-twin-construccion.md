# Glosario · Gemelos digitales en construcción
Fuente principal: ficha `fichas/ciencia/lit-digital-twin-construccion.md` (27-nov-2026).

- **gemelo digital (digital twin, DTw)**: representación digital de una entidad objetivo con conexiones de datos que permiten la convergencia entre los estados físico y digital a una tasa de sincronización adecuada. En este proyecto solo se dice si el 3D se actualiza con datos medidos de obra ligados por IFC GUID (ver criterio de 5 condiciones). ISO/IEC 30173:2023 §3.1.1.
- **entidad objetivo (target entity)**: la cosa real (elemento, sistema, proceso) que el gemelo representa; en obra, cada elemento del IFC que se sigue. ISO/IEC 30173:2023 §3.1.3.
- **sincronización**: acción de dejar en el mismo estado la entidad física y la digital; la tasa la define el uso (diaria para avance, minutos para seguridad). ISO/IEC 30173:2023 §3.1.20.
- **lazo de control (control loop)**: el gemelo recibe datos de la entidad y le devuelve datos que modifican su comportamiento; capacidad posible, no mínima. ISO/IEC 30173:2023 §3.1.14.
- **modelo digital**: representación sin flujo automático de datos con el objeto físico (un BIM, un visor 3D, una maqueta). Kritzinger et al. 2018, doi 10.1016/j.ifacol.2018.08.474.
- **sombra digital (digital shadow)**: el modelo recibe datos del objeto físico de forma automática, pero no devuelve nada; aquí, «modelo sincronizado con la obra». Kritzinger et al. 2018.
- **DTC (Digital Twin Construction)**: modo de gestionar la construcción que cierra lazos de control PDCA comparando lo planificado con lo medido; no es «BIM con sensores». Sacks et al. 2020, doi 10.1017/dce.2020.16.
- **PII (Project Intent Information)**: información de intención: lo diseñado y lo planificado (IFC de diseño, programa 4D). Sacks et al. 2020.
- **PSI (Project Status Information)**: información de estado: lo construido y lo ejecutado, versionado y sellado con la fecha en que se midió (en Alertín, eventos confirmados con foto). Sacks et al. 2020.
- **PIK / PSK (Project Intent / Status Knowledge)**: conocimiento derivado: predicciones de desempeño del diseño (PIK) y juicio de conformidad del estado contra la intención, con su tolerancia (PSK). Sacks et al. 2020.
- **evaluación de conformidad**: comparación de PSI contra PII con un umbral (tolerancia); suele requerir juicio humano. Sacks et al. 2020 §5.1.
- **CDT (Construction Digital Twin)**: gemelo de la etapa de construcción en tres generaciones (BIM mejorado, monitoreo semántico con IoT, gemelo semántico con agentes de IA). Boje et al. 2020, doi 10.1016/j.autcon.2020.103179.
- **DTP / DTI / DTA**: prototipo (la versión de diseño), instancia (una por cada objeto real producido) y agregado (el conjunto de instancias) de gemelo. Grieves & Vickers 2017, doi 10.1007/978-3-319-38756-7_4.
- **elemento observable (OME)**: en manufactura, lo que tiene presencia u operación observable (personal, equipo, material, proceso, instalación, entorno, producto, documento). ISO 23247-1:2021 §3.2.5.
- **método de identificación digital**: forma de identificar cada elemento y su gemelo (UUID, número de parte); en obra, el IFC GlobalId. ISO 23247-1:2021 §3.2.1.
- **IFC GlobalId (GUID)**: identificador único de 22 caracteres de cada entidad en un archivo IFC (ISO 16739); es la llave que une evento de obra y elemento del modelo. buildingSMART, ISO 16739.
- **twin-washing**: llamar «gemelo digital» a un BIM, visor o modelo as-built que no se actualiza con datos medidos; término de industria, no académico (la crítica académica está en Sacks 2020, Wright & Davidson 2020, Agrawal et al. 2022). [I] término.
- **Gemini Principles**: nueve principios del Centre for Digital Built Britain para gemelos del entorno construido del Reino Unido; definen gemelo como «representación digital realista de activos, procesos o sistemas». Bolton et al. 2018, doi 10.17863/CAM.32260.
- **escalera de Deng**: cinco niveles de BIM a gemelo: BIM estático, simulación, BIM + IoT, BIM + IA predictiva, gemelo con control automático. Deng et al. 2021, doi 10.36680/j.itcon.2021.005.
