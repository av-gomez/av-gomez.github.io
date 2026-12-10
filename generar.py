# Genera el sitio estatico en docs/. Uso: python generar.py
# Para agregar un proyecto: suma un diccionario a PROYECTOS y vuelve a correr este archivo.
import html, os, re, shutil
import contenido_en as EN

DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
SITE = "https://av-gomez.github.io"
NOMBRE = "Amanda Gomez Flores"
BIO = ("Estudiante de último ciclo de Economía en la PUCP (egreso: marzo de 2027) y practicante de investigación en IPA Perú. "
       "Trabajo con evaluaciones de impacto, limpieza y control de calidad de encuestas y econometría aplicada con microdatos peruanos, en salud, educación y políticas sociales.")
CV_PDF = "/files/CV_Amanda_Gomez_Flores.pdf"
CORREO = "amanda.gomez@pucp.edu.pe"
GITHUB = "https://github.com/av-gomez"
LINKEDIN = "https://www.linkedin.com/in/amanda-gomez-flores"
POST_LES = "https://lespucp.wixsite.com/laboratorio-de-estud/post/el-tiempo-que-nos-falta-pobreza-de-tiempo-g%C3%A9nero-y-el-rol-pendiente-de-las-pol%C3%ADticas-p%C3%BAblicas-en-e"

TIPOS = [
    ("inv", "Investigación", "Preguntas de salud, género y brechas con microdatos, y mis asistencias de investigación."),
    ("datos", "Dashboards y datos", "Sitios que cualquiera puede abrir, filtrar y revisar."),
    ("ia", "IA y agentes", "Herramientas de Claude Code, modelos y texto extraído de archivos."),
    ("imp", "Impacto y gestión", "Organizaciones estudiantiles, emprendimiento y rendición de cuentas."),
]

def L(texto, url):
    return f'<a href="{url}">{texto}</a>'

STREAMLIT = "Está en Streamlit Community Cloud: si estuvo inactivo, tarda un momento en despertar."

PROYECTOS = [
 dict(slug="tesis-proveedor-salud", tipo="inv", destacado=True,
  titulo="Tesis: ¿a dónde acude un peruano cuando se enferma?",
  pregunta="¿Qué lleva a una persona con una necesidad de salud a elegir lo público, lo privado, la farmacia o no atenderse?",
  num="50.8 %", num_label="no busca atención", img="proyecto-tesis.webp", alt="Elección de proveedor de salud por percentil de ingreso", fit="contain",
  stats=[("50.8 %","no busca atención"),("23.2 %","va a una farmacia"),("+17.2 pp","uso del sistema público asociado al SIS"),("17,339","observaciones persona-año")],
  links=[("Leer resumen","#resumen"),("Fuente: INEI","https://www.inei.gob.pe/")],
  texto=['ENAHO Panel 2022-2024, personas de 18 a 65 años. Logit multinomial con efectos aleatorios correlacionados (enfoque de Mundlak), que separa lo que cambia en la misma persona entre años de lo que difiere entre personas.',
         'Agrego indicadores provinciales del entorno sanitario: demora para conseguir cita, tiempo de traslado, tiempo de espera y experiencia de atención. Todo en Stata y Python.',
         'Tesis de licenciatura en Economía, PUCP. Asesor: Pedro Francke. Primer puesto (1/87) en Seminario de Tesis 1.'],
  nota="Primera figura: composición de la elección por percentil de ingreso real per cápita. Elaboración propia con la ENAHO Panel 2022-2024.",
  galeria=[("tesis-aluvial.webp","Cómo cambian de proveedor las mismas personas entre 2022, 2023 y 2024. Panel balanceado.")],
  resumen=True),

 dict(slug="lis-dashboard", tipo="datos", destacado=True,
  titulo="Dashboard de variables del LIS para 54 países",
  pregunta="¿En qué países y años se pueden estudiar a la vez pensiones no contributivas y gasto de bolsillo en salud?",
  num="1,060", num_label="bases auditadas en 54 países", img="lis-dashboard.webp", alt="Matriz de disponibilidad de variables del LIS",
  stats=[("118","variables auditadas"),("1,060","bases de datos"),("54","países"),("5","vistas del sitio")],
  links=[("Abrir demo","https://lis.amandavalery.workers.dev/")],
  texto=[f'Como asistente de investigación de la Dra. Isabel Guerrero (Departamento de Economía, PUCP), revisé la disponibilidad y la calidad de cada variable del {L("Luxembourg Income Study","https://www.lisdatacenter.org/")}, por ejemplo <code>hi31</code> pensión no contributiva, <code>hc6</code> gasto en salud y <code>dhi</code> ingreso disponible.',
         'El sitio tiene cinco vistas: combinaciones sugeridas, matriz de disponibilidad, cruce libre, ficha por país y diccionario. Para cualquier combinación de variables muestra en qué países y años están disponibles al mismo tiempo.'],
  demo="https://lis.amandavalery.workers.dev/", nota="Los microdatos del LIS no se redistribuyen. El sitio solo muestra metadatos de disponibilidad.",
  galeria=[("lis-combinaciones.webp","Vista de combinaciones sugeridas")]),
 dict(slug="portal-180dc", tipo="imp",
  titulo="Portal de transparencia financiera de 180DC PUCP",
  pregunta="¿Cómo verifica cualquier miembro en qué se gasta el dinero del grupo, sin saber programar?",
  num="6", num_label="informes mensuales que cuadran mes a mes", img="180dc-portal.webp", alt="Portada del portal de transparencia de 180DC PUCP",
  stats=[("6","informes mensuales"),("2","ciclos: 2026-1 y 2026-2"),("S/ 92.87","cierre de 2026-1 igual a la apertura de 2026-2")],
  links=[("Abrir portal","https://av-gomez.github.io/sitio_180dc/"),("Código","https://github.com/av-gomez/sitio_180dc")],
  texto=['La tesorería llena un Excel por mes y escribe en <code>config_mes.py</code> para qué fue cada gasto. <code>build.py</code> lee los Excel, calcula ingresos, egresos operativos, inversión y saldo, y genera el sitio estático. GitHub Actions lo publica en cada push.',
         'El script comprueba que el saldo final de cada mes sea el saldo inicial del siguiente. Cada mes trae su Excel descargable para revisar línea por línea. El README está escrito para personas que no programan.']),
 dict(slug="chacra-clara", tipo="datos",
  titulo="Chacra Clara: tamizaje satelital de parcelas de café y cacao",
  pregunta="¿Cómo puede una cooperativa revisar, parcela por parcela, si hubo deforestación después de 2020, como exige la Unión Europea?",
  num="31/12/2020", num_label="fecha de corte de la EUDR que revisa cada parcela", img="proyecto-chacra-clara.webp", alt="Imagen Sentinel-2 de una parcela en Sandia, Puno, antes y después",
  stats=[("Streamlit","app pública"),("Sentinel-2","imágenes satelitales abiertas"),("EUDR","Reglamento (UE) 2023/1115")],
  links=[("Abrir demo","https://chacra-clara.streamlit.app"),("Código","https://github.com/av-gomez/chacra-clara")],
  texto=['Proyecto final de la Diplomatura de Ciencia de Datos para las Ciencias Sociales y la Gestión Pública (Q-LAB PUCP), noviembre de 2026. La app valida la geometría de cada parcela, la cruza con datos abiertos de pérdida de bosque y la clasifica como sin deforestación detectada, revisar o posible deforestación después de 2020.',
         'Es una herramienta de tamizaje para apoyar la debida diligencia de cooperativas y exportadoras. No es una certificación oficial: el resultado final lo valida un técnico.'],
  nota=STREAMLIT, galeria=[("chacra-resultados.webp","Resultados por parcela en un escenario de prueba")]),
 dict(slug="salud-ipress", tipo="datos",
  titulo="Dashboard: ¿dónde te atiendes si te enfermas?",
  pregunta="¿Más establecimientos de salud significan más capacidad en cada departamento?",
  num="61.8 %", num_label="de los hospitales de III nivel están en Lima y Callao", img="proyecto-ipress.webp", alt="Dashboard de la oferta de salud en el Perú",
  stats=[("61.8 %","de los hospitales de III nivel, en Lima y Callao (34 de 55)"),("35.7 %","de la población vive ahí"),("16 de 25","departamentos sin hospital de III nivel"),("20,774","establecimientos, corte a 2017")],
  links=[("Abrir demo","https://av-gomez.github.io/salud-peru-ipress/web/"),("Código","https://github.com/av-gomez/salud-peru-ipress"),("LinkedIn","https://lnkd.in/p/du6VJm3q")],
  texto=[f'Limpié el {L("registro IPRESS del MINSA","https://www.datosabiertos.gob.pe/dataset/minsa-ipress")}, lo crucé con el Censo 2017 y publiqué un dashboard con 6 indicadores y 6 visualizaciones que se recalculan con los filtros. La correlación entre densidad de establecimientos y hospitales de II y III nivel por habitante es 0.15.',
         'También hice un reel de 54 segundos narrado con mi voz clonada con IA, con el aviso visible durante todo el video.'],
  galeria=[("ipress-graficos.webp","Ranking, dispersión, composición y aperturas por año"),("ipress-reel.webp","Fotogramas del reel")],
  video="Reel: dónde te atiendes"),
 dict(slug="incendios", tipo="datos",
  titulo="Incendios forestales de octubre de 2026 vistos por satélite",
  pregunta="¿Dónde arde, es una temporada excepcional y cuánto se quemó?",
  num="8,521", num_label="focos de calor en 7 días", img="proyecto-incendios.webp", alt="Mapa de focos de calor por distrito e incendios activos", fit="contain",
  stats=[("8,521","focos en 7 días"),("645","distritos"),("+74 %","sobre la media 2012-2025"),("1,946 ha","quemadas en Curahuasi")],
  links=[("Código e informe","https://github.com/av-gomez/incendios-peru-2026"),("Monitor de Incendios Perú","https://alexanderquispe.github.io/incendios-peru/")],
  texto=['Un informe con datos públicos (VIIRS, Sentinel-2, WorldPop), con corte al 21 de octubre de 2026 y sin índices compuestos: cada variable se reporta medida, por separado.',
         'También fui una de los 32 estudiantes que construyeron el Monitor de Incendios Perú, un monitor abierto del curso de Alexander Quispe (Q-LAB PUCP).',
         'Además hice un reel de 58 segundos, con guion revisado por mí contra el informe y voz clonada con aviso visible.'],
  galeria=[("incendios-dnbr.webp","Área quemada en Curahuasi, Sentinel-2")], video="Reel: incendios forestales"),
 dict(slug="crecimiento-mineria", tipo="datos",
  titulo="Crecimiento regional y minería en el Perú, 2007 a 2019",
  pregunta="¿Qué regiones crecieron más y tuvo que ver la minería?",
  num="+298 %", num_label="VAB por habitante de Apurímac", img="proyecto-crecimiento.webp", alt="Dashboard de crecimiento regional",
  stats=[("+298 %","Apurímac, con el salto en 2016"),("10 a 61 %","peso de la minería en Apurímac"),("24","departamentos"),("13","años")],
  links=[("Abrir demo","https://grupo9-crecimiento-regional.streamlit.app/"),("Código","https://github.com/av-gomez/assignment_2_grupo_9/tree/main/assignment_3")],
  texto=['Trabajo grupal de Fundamentos de Python (Grupo 9). Dashboard en Streamlit con filtros, dispersión, mapa y tabla. Solo Madre de Dios (-23 %) y Moquegua (-3 %) retrocedieron.','Son asociaciones, no causas.'],
  nota=STREAMLIT),

 dict(slug="skills-enaho", tipo="ia",
  titulo="Tres skills que limpian la ENAHO 2024 y replican la pobreza oficial",
  pregunta="¿Puede un agente limpiar la ENAHO y llegar a la cifra del INEI?",
  num="27.58 %", num_label="de pobreza, frente a 27.6 % del INEI", img="proyecto-skills-enaho.webp", alt="Mapa de pobreza monetaria por departamento, Perú 2024", fit="contain",
  stats=[("27.58 %","pobreza obtenida"),("27.6 %","cifra oficial del INEI"),("108,664","residentes, igual que el INEI"),("3","skills encadenadas")],
  links=[("Código","https://github.com/av-gomez/skills-enaho")],
  texto=[f'Escribí tres skills de {L("Claude Code","https://claude.com/claude-code")}: <code>limpiando-enaho</code> une los módulos y valida las cifras, <code>graficando-enaho</code> hace barras por área, sexo o edad, y <code>mapeando-enaho</code> hace un mapa por departamento unido por código de ubigeo.',
         'Las skills de gráfico y mapa piden correr primero la de limpieza si falta la base.'],
  galeria=[("enaho-area.webp","Pobreza por área de residencia, generada por la skill de gráficos")]),
 dict(slug="mcp-bcrp", tipo="ia", destacado=True,
  titulo="Servidor MCP que conecta a Claude con las series oficiales del BCRP",
  pregunta="¿Responde mejor un asistente de IA si consulta la fuente oficial?",
  num="10 de 10", num_label="aciertos con el MCP; ninguno sin él", img="proyecto-mcp-bcrp.webp", alt="Comparación de aciertos de Claude con y sin el MCP", fit="contain",
  stats=[("10 de 10","aciertos con el MCP"),("0 de 10","aciertos sin él"),("17,167","series del BCRP"),("4","herramientas")],
  links=[("Código","https://github.com/av-gomez/mcp-bcrp"),("Informe","https://github.com/av-gomez/mcp-bcrp/blob/master/informe.md")],
  texto=[f'Un servidor {L("MCP","https://modelcontextprotocol.io")} en Python para buscar series, descargar datos, resumir y comparar. Cada número viene con el código de la serie, el periodo y la URL de las {L("estadísticas del BCRP","https://estadisticas.bcrp.gob.pe/estadisticas/series/")}. Las cuentas las hace Python, no el modelo.',
         f'La prueba usó 10 preguntas sobre cifras recientes con Claude Haiku. Con el mismo enfoque hice un servidor para indicadores del {L("Banco Mundial","https://github.com/av-gomez/mcp-bancomundial")}.']),
 dict(slug="clasificador-titulares", tipo="ia",
  titulo="Clasificador de titulares de noticias peruanas con un Transformer",
  pregunta="¿Se pueden clasificar titulares sin anotación manual masiva?",
  num="0.92", num_label="F1 macro, frente a 0.72 de la línea base", img="proyecto-titulares.webp", alt="Dashboard del clasificador de titulares",
  stats=[("0.92","F1 macro en test"),("0.72","línea base zero-shot"),("400","titulares de 2 medios"),("4","categorías")],
  links=[("Abrir demo","https://clasificador-titulares-pe.streamlit.app/"),("Modelo","https://huggingface.co/av-gomez/clasificador-titulares-pe"),("Código","https://github.com/av-gomez/python-intermedio-qlab/tree/main/tarea_1")],
  texto=['Titulares de La República y El Comercio, recolectados respetando <code>robots.txt</code> y etiquetados por un LLM local. Un DistilBERT ajustado en CPU clasifica titulares nuevos en vivo en un dashboard de Streamlit.'],
  nota=STREAMLIT),
 dict(slug="ocr-voz", tipo="ia",
  titulo="De documentos escaneados y audios peruanos a texto buscable",
  pregunta="¿Se puede volver buscable un archivo de documentos y entrevistas?",
  num="0.032", num_label="de WER en audio con faster-whisper", img="proyecto-ocr-voz.webp", alt="Dashboard de evaluación de OCR y transcripción",
  stats=[("0.032","WER en audio"),("0.475","CER en documentos"),("25","documentos"),("50.5 min","de audio en 26 clips")],
  links=[("Abrir demo","https://av-gomez-tarea2.streamlit.app"),("Código","https://github.com/av-gomez/tarea_2")],
  texto=['Comparé tres motores de OCR y dos de transcripción, con licencias revisadas y seudonimización. El CER de PaddleOCR es 0.22 en fotos, 0.48 en impresos y 0.81 en manuscritos.','Sirve para impresos y habla de estudio. Los manuscritos coloniales y las entrevistas en la calle aún necesitan corrección humana.'],
  nota=STREAMLIT),

 dict(slug="servicios-basicos-censos", tipo="inv",
  titulo="Agua, desagüe y luz por distrito: Censos 2007 y 2017",
  pregunta="¿Se cerró la brecha de servicios básicos entre distritos rurales y urbanos?",
  num="44.6 a 26.1", num_label="puntos de brecha en agua; en desagüe casi no cambió", img="proyecto-censos.webp", alt="Brecha urbano rural en agua, alumbrado y desagüe", fit="contain",
  stats=[("44.6 a 26.1","brecha en agua"),("47.3 a 21.2","brecha en alumbrado"),("57.1 a 53.3","brecha en desagüe"),("1,830","distritos")],
  links=[("Ver reporte","/files/reporte_servicios_basicos.html")],
  texto=['Trabajo final grupal de Fundamentos de R (diplomatura Q-LAB PUCP), con Oscar Chávez, Fabricio Luna y Karen Macedo. Limpieza de los Censos Nacionales 2007 y 2017, indicadores por distrito y reporte reproducible en Quarto. A nivel nacional, el acceso a agua subió de 63.7 % a 78.6 %.'],
  galeria=[("censos-departamentos.webp","Acceso a servicios por departamento, 2007 y 2017")]),
 dict(slug="pobreza-de-tiempo", tipo="inv",
  titulo="Pobreza de tiempo y género en el Perú",
  pregunta="¿Cómo se reparte el trabajo no remunerado y qué falta en las políticas públicas?",
  num="4 h 48", num_label="al día en mujeres, frente a 1 h 35 en hombres", img="les-enut-grafico.webp", alt="Horas diarias por tipo de trabajo, según sexo", fit="contain", oscuro=True,
  stats=[("4 h 48 min","trabajo no remunerado, mujeres"),("1 h 35 min","trabajo no remunerado, hombres"),("2010 a 2024","periodo del estudio")],
  links=[("Leer estudio",POST_LES),("Post en Instagram","https://www.instagram.com/p/DKNPkrjuEAY/")],
  texto=[f'Estudio de caso publicado en el {L("Laboratorio de Estudios Sociales","https://lespucp.wixsite.com/laboratorio-de-estud")}: Ybañez, M. y Gomez, A. (2025). <em>El tiempo que nos falta: Pobreza de tiempo, género y el rol pendiente de las políticas públicas en el Perú</em>. Las cifras vienen de la Encuesta Nacional de Uso del Tiempo 2024 (INEI).'],
  galeria=[("les-enut-efectos.webp","Pieza de difusión del LES sobre los efectos en las mujeres")]),
 dict(slug="elecciones-edicion-les", tipo="inv",
  titulo="Comparación de planes de gobierno y edición académica en el LES",
  pregunta="¿Lo que un candidato dice en el debate está en su plan de gobierno?",
  num="3 colores", num_label="para comparar 2 candidatos en salud y educación", img="les-semaforo.webp", alt="Explicación del semáforo: verde, amarillo y rojo", fit="contain", oscuro=False,
  stats=[("2","candidatos comparados"),("2","temas: salud y educación"),("3","colores del semáforo"),("3","columnas revisadas, aquí abajo")],
  links=[("LES en Instagram","https://www.instagram.com/les.pucp/"),("Sitio del LES","https://lespucp.wixsite.com/laboratorio-de-estud")],
  texto=['Apoyé directamente la comparación de planes de gobierno de las Elecciones 2026. El semáforo indica si la propuesta está y se explica, está pero no se explica, o no se encuentra en el plan. También apoyé la guía <em>Propuestas en verde</em> y el conversatorio <em>Nakama y nación</em>.',
         f'Como subdirectora de la Comisión de Investigación Académica revisé que los textos estén bien escritos, tengan buen contenido académico y puedan pasar por otros expertos. Algunas columnas que revisé: {L("PBI y bienestar social","https://www.instagram.com/p/DYkuoJrFgam/")}, {L("vouchers y educación pública","https://www.instagram.com/p/DOY-XBbDgQp/")} y {L("polarización y derechos humanos","https://www.instagram.com/p/DdmeCgHltEh/")}.'],
  galeria=[("les-semaforo-educacion.webp","Semáforo aplicado a educación"),("les-propuestas-verde.webp","Guía Propuestas en verde"),("les-nakama.webp","Conversatorio Nakama y nación")]),

 dict(slug="ra-misfits", tipo="inv", grupo="ra", con="Isabel Guerrero",
  titulo="Planes de calidad de vida y bienestar comunal",
  pregunta="¿Cómo se relacionan los planes de calidad de vida de las comunidades con su bienestar?",
  num="4 fuentes", num_label="complementarias para el análisis de salud y educación", img="portadas/ra-misfits.webp", alt="Portada del proyecto",
  stats=[("RENIPRESS","establecimientos de salud"),("IRA/EDA","infecciones respiratorias y diarreicas"),("Gasto público","por sector"),("Censo educativo","indicadores de educación")],
  links=[],
  texto=['Asistencia de investigación en el estudio de Cathy Rubiños e Isabel Guerrero sobre planes de calidad de vida y bienestar comunal. El estudio usa una base cualitativa y cuantitativa construida a partir de entrevistas en comunidades.',
         'Hice el análisis de salud y educación con bases complementarias: establecimientos de salud (RENIPRESS), casos de infecciones respiratorias y diarreicas agudas (IRA/EDA), gasto público y censos educativos. También preparé visualizaciones y presentaciones.'],
  nota="Estudio en curso: aquí no se muestran sus resultados."),
 dict(slug="ra-movilidad", tipo="inv", grupo="ra", con="Guerrero y Alba-Vivar",
  titulo="Movilidad urbana y rendimiento académico",
  pregunta="¿Cómo se relaciona la movilidad en la ciudad con el rendimiento académico de los estudiantes?",
  num="Panel", num_label="construido a partir de registros administrativos", img="portadas/ra-movilidad.webp", alt="Portada: rutas sobre una ciudad",
  stats=[("Python","limpieza, mapas y geolocalización"),("API de Google","consultas de rutas y ubicaciones"),("6 meses","marzo a agosto de 2026")],
  links=[("Investigación de Alba-Vivar","https://fabiolaalbavivar.com/research")],
  texto=['Con las profesoras Fabiola Alba-Vivar e Isabel Guerrero, en un estudio sobre movilidad y rendimiento académico con registros administrativos de la PUCP.',
         'Hice la revisión de literatura, la limpieza y construcción de variables, la búsqueda de bases complementarias y la construcción de la base panel. Geolocalicé direcciones con Python y la API de Google, e hice mapas, gráficos y presentaciones.'],
  nota="Aquí no se muestran resultados no publicados de esta investigación."),
 dict(slug="ra-francke", tipo="inv", grupo="ra", con="Pedro Francke",
  titulo="Mortalidad de la niñez indígena en la selva peruana",
  pregunta="¿Qué factores explican que los niños indígenas amazónicos tengan una mortalidad mayor?",
  num="Publicado", num_label="en Anales de la Facultad de Medicina, UNMSM", img="portadas/ra-francke.webp", alt="Portada: Stata y microdatos censales",
  stats=[("Stata","análisis y tablas de regresión"),("4 meses","diciembre de 2025 a marzo de 2026"),("Apoyo","envío a la revista")],
  links=[("Leer artículo","https://revistasinvestigacion.unmsm.edu.pe/index.php/anales/article/view/32769")],
  texto=['Como asistente de investigación del profesor Pedro Francke, hice análisis en Stata, visualizaciones y tablas de regresión, y apoyé el envío a la revista del artículo <em>Mortalidad de la niñez indígena en la selva peruana: factores asociados y discriminación</em> (Francke, Huaroto y Vivas).',
         f'Pedro Francke también es el asesor de {L("mi tesis","/proyectos/tesis-proveedor-salud/")}.'],
  nota="Participé como asistente de investigación, no como coautora."),
 dict(slug="ra-francke-2", tipo="inv", grupo="ra", con="Pedro Francke",
  titulo="Desigualdades persistentes en la maternidad adolescente",
  pregunta="¿Qué brechas persisten en la maternidad adolescente en el Perú entre 1981 y 2017?",
  num="Q1", num_label="publicado en SSM - Population Health", img="portadas/ra-francke-2.webp", alt="Portada: Stata y microdatos censales",
  stats=[("Censos","microdatos de 1981 a 2017"),("Stata","análisis y tablas"),("Interseccionalidad","análisis posterior con censos")],
  links=[("Leer artículo","https://www.sciencedirect.com/science/article/pii/S2352827326000273")],
  texto=['Apoyé el análisis en Stata y el envío a la revista del artículo <em>Persistent inequalities in adolescent motherhood in Peru (1981-2017): From wide approaches to intercategorical mapping</em> (Francke, Huaroto, Vivas y Mendoza).',
         'Después hice un análisis de interseccionalidad con censos nacionales: limpieza según el diseño del estudio, gráficos, tablas y revisión de literatura.'],
  nota="Participé como asistente de investigación, no como coautora."),
 dict(slug="ipa-emc", tipo="inv", grupo="ra", con="IPA Perú",
  titulo="Eligiendo mi Camino: evaluación de tutores de IA en colegios de Lima",
  pregunta="¿Qué efecto tiene un tutor de IA en estudiantes de 5.º de secundaria?",
  num="105 colegios", num_label="en la línea final 2, en cuatro zonas de Lima", img="portadas/ipa-emc.webp", alt="Portada: tres grupos de colegios en un diseño experimental",
  stats=[("105","colegios en la línea final 2"),("3","grupos: dos tutores y control"),("152","audios cualitativos organizados, de 95 colegios")],
  links=[("Programa en el Banco Mundial","https://www.worldbank.org/en/country/peru/brief/eligiendo-mi-camino"),("IPA Perú","https://www.poverty-action.org/peru")],
  texto=['IPA evalúa este programa, financiado por el Banco Mundial y ganador del Premio de Innovación del Grupo Banco Mundial, con un diseño experimental. Tiene un tutor de matemáticas y un tutor vocacional con IA.',
         '<strong>Qué hago:</strong> limpié las auditorías del endline en Stata, diseñé el tracker de agendamiento de la línea final 2 y corregí el dashboard de avance de campo (unas 4,800 fórmulas revisadas). Preparé en LaTeX/Beamer la capacitación de encuestadores, asigné visitas de auditoría y revisé los cruces entre las bases de IPA y del Banco Mundial. Antes organicé 152 audios y unas 520 fichas del componente cualitativo.'],
  nota="Evaluación en curso: aquí solo aparecen el diseño general y mis tareas, sin resultados ni datos."),
 dict(slug="ipa-eib", tipo="inv", grupo="ra", con="IPA Perú",
  titulo="Encuesta a docentes de Escuelas Interculturales Bilingües",
  pregunta="¿Cómo se forman y qué prácticas tienen los docentes que enseñan en dos lenguas?",
  num="4 países", num_label="con el mismo instrumento: Ecuador, Guatemala, Surinam y Perú", img="portadas/ipa-eib.webp", alt="Portada: cuatro países de la encuesta",
  stats=[("4","países con el mismo instrumento"),("SurveyCTO","recolección"),("Stata","limpieza y reportes"),("R Shiny","dashboard de avance")],
  links=[("IPA Perú","https://www.poverty-action.org/peru")],
  texto=['Estudio comparativo financiado por el BID. La encuesta es autoadministrada y pregunta por formación, dominio de la lengua, relación con la comunidad, prácticas del modelo EIB, materiales e intención de seguir enseñando.',
         '<strong>Qué hago:</strong> adapté el do-file de limpieza para incluir a Perú y comprobé con una prueba de regresión que los otros tres países no cambiaban. Descargo los datos de SurveyCTO, actualizo los reportes de Surinam en Stata y el dashboard de avance de Perú en R Shiny, y coordiné a 196 especialistas de DRE y UGEL de 23 regiones para el seguimiento de la encuesta.'],
  nota="Estudio en curso: aquí solo aparecen el diseño general y mis tareas, sin resultados ni datos."),

 dict(slug="rikuy-salud", tipo="imp",
  titulo="Rikuy Salud: orientarse en el sistema de salud público",
  pregunta="¿Cómo ayudar a un paciente a saber a qué establecimiento ir?",
  num="41.8 %", num_label="de 8,946 establecimientos en Lima sin ubicación válida", img="proyecto-rikuy.webp", alt="Mapa de establecimientos de salud en Lima por institución",
  stats=[("8,946","establecimientos activos en Lima"),("41.8 %","sin ubicación válida"),("92.9 %","privados u otros"),("5","personas en el equipo")],
  links=[("Abrir mapa","/files/mapa_rikuy.html")],
  texto=[f'Sobre el {L("registro RENIPRESS","https://www.datosabiertos.gob.pe/dataset/registro-nacional-de-entidades-prestadoras-de-servicios-de-salud-renipress")} (corte al 30 de septiembre de 2026) planteamos un MVP centrado en una sola función: orientar y rutear. Lo desarrollamos en el Laboratorio de Emprendimientos 2026 de EQUIPU PUCP, un programa con más de 80 instituciones.',
         'Dejamos fuera la reserva de citas (no hay APIs públicas) y la historia clínica personal (exige cumplir la Ley 29733 de datos personales). Modelo híbrido: gratis para el usuario, ingresos por convenios con el Estado.'],
  galeria=[("rikuy-escena1.webp","Primera escena del mapa")], video="Pitch Rikuy Salud"),
 dict(slug="180dc-gestion", tipo="imp",
  titulo="Finanzas y consultoría en 180 Degrees Consulting PUCP",
  pregunta="¿Cómo consigue fondos una organización estudiantil y cómo rinde cuentas?",
  num="3 talleres", num_label="de Conexión 180, además de una rifa pro fondos", img="180dc-conexion-1.webp", alt="Afiche de un taller de Conexión 180",
  stats=[("3","talleres virtuales de Conexión 180"),("1","rifa pro fondos"),("1","ONG asesorada: Sálvame Pucallpa")],
  links=[("Conexión 180","https://www.instagram.com/p/DaGVMIxEdIf/"),("180DC PUCP en Instagram","https://www.instagram.com/180dcpucp/")],
  texto=[f'Como directora de finanzas organicé <em>Conexión 180</em>, tres talleres virtuales del 1 al 3 de julio sobre emprendimiento, finanzas con IA y finanzas personales, además de una rifa pro fondos. También sumé el {L("portal de transparencia financiera","/proyectos/portal-180dc/")}.',
         f'Antes fui consultora de estrategia para la ONG {L("Sálvame Pucallpa","https://www.facebook.com/salvamepucallpa/")}: diagnóstico organizacional y estrategia de recaudación de fondos.'],
  galeria=[("180dc-conexion-2.webp","Taller de Conexión 180"),("180dc-conexion-3.webp","Taller de Conexión 180")]),
]

PIEZAS = [
 ("les-enut-grafico.webp","ENUT 2010 y 2024","https://www.instagram.com/p/DKNPkrjuEAY/"),
 ("les-propuestas-verde.webp","Guía Propuestas en verde","https://www.instagram.com/les.pucp/"),
 ("les-semaforo.webp","Semáforo de planes de gobierno","/proyectos/elecciones-edicion-les/"),
 ("les-nakama.webp","Conversatorio Nakama y nación","https://www.instagram.com/les.pucp/"),
 ("les-enut-efectos.webp","Efectos de la pobreza de tiempo","https://www.instagram.com/p/DKN07YyMM3v/"),
]

PUBLICACIONES = [
 ("2026","Factores asociados a la elección de proveedor de salud ante un episodio de morbilidad: evidencia a partir de la ENAHO Panel (2022-2024)","Gomez, A. Tesis de licenciatura en curso, PUCP.","/proyectos/tesis-proveedor-salud/#resumen","Leer resumen","inv"),
 ("2025","El tiempo que nos falta: Pobreza de tiempo, género y el rol pendiente de las políticas públicas en el Perú","Ybañez, M. y Gomez, A. Blog del Laboratorio de Estudios Sociales (LES), PUCP.",POST_LES,"Leer estudio","imp"),
 ("2025","Determinantes del uso de servicios de salud formales en la población adulta mayor en el Perú","Gomez, A. Documento de trabajo.",None,None,"datos"),
 ("RA","Persistent inequalities in adolescent motherhood in Peru (1981-2017): From wide approaches to intercategorical mapping","Francke, P., Huaroto, C., Vivas, C. y Mendoza, R. SSM - Population Health (Q1). Participé como asistente de investigación.","https://www.sciencedirect.com/science/article/pii/S2352827326000273","Leer artículo","inv"),
 ("RA","Mortalidad de la niñez indígena en la selva peruana: factores asociados y discriminación","Francke, P., Huaroto, C. y Vivas, C. Anales de la Facultad de Medicina, UNMSM. Participé como asistente de investigación.","https://revistasinvestigacion.unmsm.edu.pe/index.php/anales/article/view/32769","Leer artículo","inv"),
]

RESUMEN_TESIS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"resumen_tesis.txt"),encoding="utf-8").read().strip()

e = html.escape
TIPO = {t[0]: t for t in TIPOS}
UI_ES = dict(proyectos="Proyectos", publicaciones="Publicaciones", cv="CV", pdf="PDF", saltar="Saltar al contenido",
    correo="Correo", cv_pdf="CV en PDF (inglés)", lima="Lima, Perú", detalle="Ver detalle",
    sobre="Economía aplicada · Evaluación de impacto · Datos", descargar="Descargar CV", ver="Ver proyectos",
    f1="países en un dashboard", f2="aciertos con mi MCP", f3="Seminario de Tesis 1",
    c1="bases auditadas", c2="observaciones en mi tesis", c3="pobreza replicada de la ENAHO", c4="informes financieros públicos",
    mejores="Proyectos destacados", mejores_sub="Abre la demo, mira el código o entra al detalle.",
    todos="Todos los proyectos, por tipo", destacado="Destacado de este tipo:",
    piezas="Investigación convertida en piezas para todos", piezas_sub="Parte de lo que coordiné y apoyé en el",
    les="Laboratorio de Estudios Sociales", donde="Dónde he trabajado", cv_completo="Ver el CV completo",
    p1="Practicante de investigación", p2="Asistente de investigación", p3="Subdirectora de investigación académica", p4="Consultora y directora de finanzas",
    p1f="ago. 2026 - presente", p2f="mar. - dic. 2026", p3f="mar. 2025 - oct. 2026", p4f="ago. 2025 - jul. 2026",
    p2n="Departamento de Economía, PUCP", p3n="Laboratorio de Estudios Sociales", herr=["Stata","R y Quarto","Python","SQL","SurveyCTO","LaTeX","GitHub Actions","Claude Code"],
    que="Qué hice", prueba="Pruébalo aquí", resumen="Resumen de la tesis", anterior="Anterior", siguiente="Siguiente",
    pub_sub="Tesis, estudios de caso, documentos de trabajo y artículos publicados en los que fui asistente de investigación (RA).", leer_resumen="Leer resumen", leer_estudio="Leer estudio", leer_articulo="Leer artículo",
    ra_t="Asistencia de investigación", ra_s="Proyectos en los que apoyo o apoyé a otros investigadores. Con Isabel Guerrero también hice el dashboard del", cv_bajar="Descargar PDF (inglés)", no_existe="Esta página no existe", volver="Volver al inicio")

LANG = "es"
def U(k): return (UI_ES if LANG == "es" else EN.UI)[k]
def BIOT(): return BIO if LANG == "es" else EN.BIO
def tipo_nombre(k): return TIPO[k][1] if LANG == "es" else EN.TIPOS[k][0]
def tipo_desc(k): return TIPO[k][2] if LANG == "es" else EN.TIPOS[k][1]

def tr(p):
    """Devuelve el proyecto en el idioma actual."""
    if LANG == "es":
        return p
    t = EN.P[p["slug"]]; q = dict(p)
    for k in ("titulo", "pregunta", "num_label", "alt", "texto"):
        q[k] = t[k]
    q["num"] = t.get("num", p["num"])
    ns = t.get("num_stats", {})
    q["stats"] = [(ns.get(i, n), t["stats"][i]) for i, (n, _) in enumerate(p["stats"])]
    q["links"] = [(t["links"][i], u) for i, (_, u) in enumerate(p["links"])]
    q["nota"] = t.get("nota")
    if p.get("galeria"):
        q["galeria"] = [(a, t["galeria"][i]) for i, (a, _) in enumerate(p["galeria"])]
    return q

def link_attr(u):
    return ' target="_blank" rel="noopener"' if u.startswith("http") else ""

def pagina(ruta, titulo, cuerpo, desc=None):
    desc = desc or BIOT()
    full = f"{titulo} | {NOMBRE}" if titulo != NOMBRE else NOMBRE
    ruta_es, ruta_en = ruta, "/en" + ruta
    otro = ruta_en if LANG == "es" else ruta_es
    return f'''<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/images/foto.jpg">
<meta property="og:url" content="{SITE}{ruta_es if LANG == 'es' else ruta_en}">
<link rel="alternate" hreflang="es" href="{SITE}{ruta_es}">
<link rel="alternate" hreflang="en" href="{SITE}{ruta_en}">
<link rel="icon" href="/images/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,800&family=Inter:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/estilos.css">
</head>
<body>
<a class="saltar" href="#contenido">{U("saltar")}</a>
<header class="barra">
  <a class="marca" href="/"><span class="punto"></span>Amanda Gomez</a>
  <nav>
    <a href="/#proyectos">{U("proyectos")}</a>
    <a href="/publicaciones/">{U("publicaciones")}</a>
    <a href="/cv/">{U("cv")}</a>
    <a class="cta" href="{CV_PDF}">{U("pdf")}</a>
    <span class="idioma"><a data-fijo href="{ruta_es}"{' class="activo" aria-current="true"' if LANG == 'es' else ''} lang="es">ES</a><a data-fijo href="{ruta_en}"{' class="activo" aria-current="true"' if LANG == 'en' else ''} lang="en">EN</a></span>
  </nav>
</header>
<main id="contenido">
{cuerpo}
</main>
<footer class="pie">
  <div><strong>{NOMBRE}</strong><br>{U("lima")}</div>
  <div class="pie-links">
    <a href="mailto:{CORREO}">{U("correo")}</a>
    <a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a>
    <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
    <a href="{CV_PDF}">{U("cv_pdf")}</a>
  </div>
</footer>
</body>
</html>
'''

def pills(p, con_detalle=True):
    out = []
    for lab, url in p["links"]:
        u = f'/proyectos/{p["slug"]}/{url}' if url.startswith("#") else url
        flecha = ' <span aria-hidden="true">↗</span>' if u.startswith("http") else ""
        out.append(f'<a class="pill pill-fuerte" href="{u}"{link_attr(u)}>{e(lab)}{flecha}</a>')
    if con_detalle:
        out.append(f'<a class="pill" href="/proyectos/{p["slug"]}/">{U("detalle")}</a>')
    return "".join(out)

def etiqueta(p):
    if p.get("con"):
        return ("Con " if LANG == "es" else "With ") + p["con"]
    return tipo_nombre(p["tipo"])

def tarjeta(p0):
    p = tr(p0)
    return f"""<article class="caja tipo-{p["tipo"]}">
  <a class="cubre" href="/proyectos/{p["slug"]}/" aria-label="{e(p["titulo"])}">
    <img src="/images/portadas/{p["slug"]}.webp" alt="{e(p["alt"])}" loading="lazy">
    <span class="etiqueta">{e(etiqueta(p))}</span>
    <span class="cifra"><b>{e(p["num"])}</b><small>{e(p["num_label"])}</small></span>
  </a>
  <div class="caja-cuerpo">
    <h3><a href="/proyectos/{p["slug"]}/">{e(p["titulo"])}</a></h3>
    <p>{e(p["pregunta"])}</p>
    <div class="pills">{pills(p)}</div>
  </div>
</article>"""

def inicio():
    dest = [p for p in PROYECTOS if p.get("destacado")]
    chips = "".join(f'<a class="chip tipo-{k}" href="#{k}">{e(tipo_nombre(k))} <small>{sum(p["tipo"]==k for p in PROYECTOS)}</small></a>' for k, _, _ in TIPOS)
    secciones = ""
    for k, _, _ in TIPOS:
        resto = [p for p in PROYECTOS if p["tipo"] == k and not p.get("destacado")]
        top = [p for p in PROYECTOS if p["tipo"] == k and p.get("destacado")]
        asist = [p for p in resto if p.get("grupo") == "ra"]
        ra = (f'<div class="tipo-cabeza subgrupo"><h3>{U("ra_t")}</h3><p>{U("ra_s")} <a href="/proyectos/lis-dashboard/">LIS</a>.</p></div><div class="rejilla">{"".join(tarjeta(p) for p in asist)}</div>') if asist else ""
        aviso = f'<p class="tambien">{U("destacado")} <a href="/proyectos/{top[0]["slug"]}/">{e(tr(top[0])["titulo"])}</a></p>' if top else ""
        secciones += f'''<section class="tipo-seccion tipo-{k}" id="{k}">
  <div class="tipo-cabeza"><h2>{e(tipo_nombre(k))}</h2><p>{e(tipo_desc(k))}</p>{aviso}</div>
  <div class="rejilla">{"".join(tarjeta(p) for p in resto if not p.get("grupo"))}</div>{ra}
</section>'''
    nombres = [a for _, a, _ in PIEZAS] if LANG == "es" else EN.PIEZAS
    piezas = "".join(f'<a class="pieza" href="{u}"{link_attr(u)}><img src="/images/{i}" alt="{e(n)}" loading="lazy"><span>{e(n)}</span></a>' for (i, _, u), n in zip(PIEZAS, nombres))
    c = f'''<section class="hero">
  <div class="hero-texto">
    <p class="sobre">{U("sobre")}</p>
    <h1>Amanda<br>Gomez <em>Flores</em></h1>
    <p class="bio">{e(BIOT())}</p>
    <div class="botones">
      <a class="boton amarillo" href="{CV_PDF}">{U("descargar")}</a>
      <a class="boton" href="#proyectos">{U("ver")}</a>
      <a class="boton linea" href="{GITHUB}" target="_blank" rel="noopener">GitHub</a>
      <a class="boton linea" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
      <a class="boton linea" href="mailto:{CORREO}">{U("correo")}</a>
    </div>
  </div>
  <div class="hero-foto">
    <div class="sol"></div>
    <img src="/images/foto-recorte.webp" alt="Amanda Gomez Flores">
    <a class="flota f1 tipo-datos" href="/proyectos/lis-dashboard/"><b>54</b> {U("f1")}</a>
    <a class="flota f2 tipo-ia" href="/proyectos/mcp-bcrp/"><b>10/10</b> {U("f2")}</a>
    <a class="flota f3 tipo-inv" href="/proyectos/tesis-proveedor-salud/"><b>1/87</b> {U("f3")}</a>
  </div>
</section>
<section class="cintas">
  <a class="cinta tipo-datos" href="/proyectos/lis-dashboard/"><b>1,060</b>{U("c1")}</a>
  <a class="cinta tipo-inv" href="/proyectos/tesis-proveedor-salud/"><b>17,339</b>{U("c2")}</a>
  <a class="cinta tipo-ia" href="/proyectos/skills-enaho/"><b>27.58 %</b>{U("c3")}</a>
  <a class="cinta tipo-imp" href="/proyectos/portal-180dc/"><b>6</b>{U("c4")}</a>
</section>
<section class="destacados" id="proyectos">
  <div class="titular"><h2>{U("mejores")}</h2><p>{U("mejores_sub")}</p></div>
  <div class="bento">{"".join(tarjeta(p) for p in dest)}</div>
</section>
<section class="filtro">
  <h2>{U("todos")}</h2>
  <div class="chips">{chips}</div>
</section>
{secciones}
<section class="piezas">
  <div class="titular claro"><h2>{U("piezas")}</h2><p>{U("piezas_sub")} <a href="https://lespucp.wixsite.com/laboratorio-de-estud" target="_blank" rel="noopener">{U("les")}</a>.</p></div>
  <div class="carrusel">{piezas}</div>
</section>
<section class="ruta">
  <div class="titular"><h2>{U("donde")}</h2><p><a href="/cv/">{U("cv_completo")}</a></p></div>
  <div class="ruta-cajas">
    <a class="paso tipo-ia" href="/proyectos/ipa-emc/"><small>{U("p1f")}</small><b>IPA Perú</b>{U("p1")}</a>
    <a class="paso tipo-datos" href="/proyectos/lis-dashboard/"><small>{U("p2f")}</small><b>{U("p2n")}</b>{U("p2")}</a>
    <a class="paso tipo-inv" href="/proyectos/elecciones-edicion-les/"><small>{U("p3f")}</small><b>{U("p3n")}</b>{U("p3")}</a>
    <a class="paso tipo-imp" href="/proyectos/180dc-gestion/"><small>{U("p4f")}</small><b>180 Degrees Consulting PUCP</b>{U("p4")}</a>
  </div>
  <div class="herramientas">{"".join(f"<span>{h}</span>" for h in U("herr"))}</div>
</section>'''
    return pagina("/", NOMBRE, c)

def proyecto(p0, i):
    p = tr(p0)
    stats = "".join(f'<div class="stat"><b>{e(n)}</b><span>{e(l)}</span></div>' for n, l in p["stats"])
    txt = "".join(f"<p>{x}</p>" for x in p["texto"])
    fit = " ajustar" if p.get("fit") == "contain" else ""
    osc = " oscuro" if p.get("oscuro") else ""
    demo = ""
    if p.get("demo"):
        demo = f'<section class="demo"><h2>{U("prueba")}</h2><iframe src="{p["demo"]}" title="{e(p["titulo"])}" loading="lazy"></iframe></section>'
    gal = ""
    if p.get("galeria"):
        gal = '<section class="galeria">' + "".join(f'<figure><a href="/images/{a}"><img src="/images/{a}" alt="{e(b)}" loading="lazy"></a><figcaption>{e(b)}</figcaption></figure>' for a, b in p["galeria"]) + "</section>"
    res_txt = RESUMEN_TESIS if LANG == "es" else EN.RESUMEN
    resumen = f'<section class="resumen" id="resumen"><h2>{U("resumen")}</h2><p>{e(res_txt)}</p></section>' if p.get("resumen") else ""
    nota = f'<p class="nota">{e(p["nota"])}</p>' if p.get("nota") else ""
    video = ""
    if p.get("video"):
        video = f'\n<!-- Cuando el video esté en YouTube como no listado, pega aquí:\n<iframe width="100%" height="400" src="https://www.youtube.com/embed/ID_DEL_VIDEO" title="{e(p["video"])}" allowfullscreen></iframe>\n-->\n'
    ant = tr(PROYECTOS[i-1]); sig = tr(PROYECTOS[(i+1) % len(PROYECTOS)])
    c = f'''<div class="tipo-{p["tipo"]}">
<section class="pcabeza">
  <a class="volver" href="/#{p["tipo"]}">← {e(tipo_nombre(p["tipo"]))}</a>
  <h1>{e(p["titulo"])}</h1>
  <p class="ppregunta">{e(p["pregunta"])}</p>
  <div class="pills">{pills(p, False)}</div>
</section>
<section class="stats">{stats}</section>
<div class="pcuerpo">
  <a class="pimg{fit}{osc}" href="/images/{p["img"]}"><img src="/images/{p["img"]}" alt="{e(p["alt"])}"></a>
  <div class="ptexto"><h2>{U("que")}</h2>{txt}{nota}</div>
</div>
{demo}{video}{gal}{resumen}
<nav class="vecinos">
  <a href="/proyectos/{ant["slug"]}/"><small>{U("anterior")}</small>{e(ant["titulo"])}</a>
  <a href="/proyectos/{sig["slug"]}/"><small>{U("siguiente")}</small>{e(sig["titulo"])}</a>
</nav>
</div>'''
    return pagina(f'/proyectos/{p["slug"]}/', p["titulo"], c, desc=p["pregunta"])

def publicaciones():
    items = ""
    for i, (anio, tit, cita, url, lab, tp) in enumerate(PUBLICACIONES):
        if LANG == "en":
            cita = EN.PUBLICACIONES[i]
            lab = {"Leer resumen": U("leer_resumen"), "Leer estudio": U("leer_estudio"), "Leer artículo": U("leer_articulo")}.get(lab, lab)
        flecha = ' <span aria-hidden="true">↗</span>' if url and url.startswith("http") else ""
        b = f'<div class="pills"><a class="pill pill-fuerte" href="{url}"{link_attr(url)}>{lab}{flecha}</a></div>' if url else ""
        items += f'<article class="pub tipo-{tp}"><span class="anio">{anio}</span><div><h2>{e(tit)}</h2><p>{e(cita)}</p>{b}</div></article>'
    c = f'<section class="interior tipo-inv"><h1>{U("publicaciones")}</h1><p class="ppregunta">{U("pub_sub")}</p></section><section class="pubs">{items}</section>'
    return pagina("/publicaciones/", U("publicaciones"), c)

def bloque(titulo, tipo, entradas):
    filas = ""
    for cab, sub, items in entradas:
        li = "".join(f"<li>{x}</li>" for x in items)
        filas += f'<div class="entrada"><h3>{cab}</h3><p class="sub">{sub}</p>{"<ul>"+li+"</ul>" if li else ""}</div>'
    return f'<section class="cv-bloque tipo-{tipo}"><h2>{titulo}</h2>{filas}</section>'

def cv_es(PJ):
    return [
 ("Experiencia en investigación","ia",[
  (L("Innovations for Poverty Action (IPA) Perú","https://www.poverty-action.org/peru"),"Practicante de Investigación · ago. 2026 - presente",[
    L("Eligiendo mi Camino",PJ+"ipa-emc/")+" (Banco Mundial; evaluación experimental de tutores de IA en 105 colegios de Lima): limpieza de auditorías en Stata, tracker y dashboard de avance de campo, capacitación de encuestadores en LaTeX/Beamer y organización de 152 audios cualitativos.",
    L("Encuesta a docentes EIB",PJ+"ipa-eib/")+" (BID; Perú, Ecuador, Guatemala y Surinam): adaptación del pipeline de limpieza en Stata con prueba de regresión, unas 19 mil encuestas descargadas de SurveyCTO, reportes de Surinam y dashboard en R Shiny para el MINEDU.",
    "Empadronamiento SISFOH en San Juan de Lurigancho (GIZ): evaluaciones autocalificadas con Google Apps Script y análisis de resultados en Python para 39 personas capacitadas.",
    "RCT de capital semilla para 1,670 emprendedores venezolanos (Save the Children): replicación y actualización de tablas en LaTeX, incluidas las de efectos heterogéneos (GenDML); diagnóstico de consistencia de variables en un pipeline de unos 250 do-files.",
    "Revisiones de literatura: matriz de 22 estudios para una posible evaluación del Bono de Arrendamiento (MVCS) y matriz de 32 papers para una propuesta a la Jacobs Foundation (seguimiento del RCT de Volar).",
    "Estudio cualitativo sobre trata de personas con serenazgos (Lima, Tumbes y Zarumilla): notas de campo, organización de 24 entrevistas y mapa de zonas de riesgo en Python.",
    "Desarrollo de proyectos: dos notas conceptuales para nuevas propuestas."]),
  ("Departamento de Economía, PUCP",f'Asistente de Investigación, Profs. Isabel Guerrero y {L("Fabiola Alba-Vivar","https://fabiolaalbavivar.com/")} · mar. 2026 - dic. 2026',[
    L("Movilidad urbana y rendimiento académico",PJ+"ra-movilidad/")+": base panel con registros administrativos, geolocalización con Python y la API de Google, mapas y presentaciones.",
    L("Planes de calidad de vida y bienestar comunal",PJ+"ra-misfits/")+" (Rubiños y Guerrero): análisis de salud y educación con RENIPRESS, IRA/EDA, gasto público y censos educativos.",
    L("Auditoría de 118 variables del Luxembourg Income Study",PJ+"lis-dashboard/")+" en 1,060 bases de 54 países (proyecto de Noelia Bernal e Isabel Guerrero); dashboard web de disponibilidad."]),
  ("PUCP","Asistente de Investigación, Prof. Pedro Francke · dic. 2025 - mar. 2026",[
    "Análisis en Stata, visualizaciones y tablas de regresión, y apoyo en el envío de dos artículos publicados: "+L("maternidad adolescente",PJ+"ra-francke-2/")+" (SSM - Population Health, Q1) y "+L("mortalidad de la niñez indígena",PJ+"ra-francke/")+" (Anales de la Facultad de Medicina, UNMSM).",
    "Análisis de interseccionalidad con censos nacionales."]),
 ]),
 ("Educación","datos",[
  (L("Pontificia Universidad Católica del Perú (PUCP)","https://www.pucp.edu.pe/"),"Bachillerato en Economía · 2021 - presente (egreso previsto: marzo de 2027)",[
    "Cursos relevantes: Econometría Intermedia, Economía Pública, Pobreza, Desigualdad y Políticas Sociales, Economía del Comportamiento y Experimental, Organización Industrial, Finanzas Corporativas.",
    L("Tesis",PJ+"tesis-proveedor-salud/")+': "Factores asociados a la elección de proveedor de salud ante un episodio de morbilidad: evidencia a partir de la ENAHO Panel (2022-2024)". Asesor: Pedro Francke.']),
  (L("Q-LAB PUCP","https://qlab.pucp.edu.pe/"),"Diplomatura de Especialización en Ciencia de Datos para las Ciencias Sociales y Gestión Pública · 2026 - abr. 2027 (en curso)",["Cursos: Fundamentos de Python, Fundamentos de R, Python Intermedio, Machine Learning, entre otros. Proyecto final: "+L("Chacra Clara",PJ+"chacra-clara/")+"."]),
  ("Q-LAB PUCP, Summer School de Métodos Cuantitativos","ene. - feb. 2025",[
    "Econometría Aplicada Avanzada (32 h; Rubin, DiD, IV, control sintético, RDD). Nota 16.","Introducción a Machine Learning para CCSS y Gestión Pública (32 h). Nota 16.","Machine Learning para Macroeconomía (32 h; series de tiempo, deep learning). Nota 16.","Fundamentos de Programación en Python (16 h). Nota 18."]),
 ]),
 ("Liderazgo, consultoría y emprendimiento","imp",[
  (L("Laboratorio de Estudios Sociales (LES), PUCP",PJ+"elecciones-edicion-les/"),"Subdirectora de la Comisión de Investigación Académica · ago. 2025 - oct. 2026 (miembro desde mar. 2025)",["Trabajo editorial, revisión de columnas y preparación de materiales para eventos. Estudio sobre "+L("pobreza de tiempo y género",PJ+"pobreza-de-tiempo/")+"."]),
  ("Revista Económica, PUCP","Área de Investigación Académica · jul. 2025 - presente (marketing digital, mar. - jul. 2025)",[
    "Redactora y luego editora de Políticas Públicas: coordinación con profesores para la revisión de estudios del área.",
    "Viaje anual de investigación a Trujillo (ago. 2026): recolección de datos de precios en mercados, puestos pesqueros y productores de arroz; taller de finanzas y emprendimiento."]),
  (L("180 Degrees Consulting PUCP",PJ+"180dc-gestion/"),"Directora de Finanzas y Recaudación (mar. - jul. 2026) · Consultora de estrategia (ago. 2025 - feb. 2026)",[
    "Registro contable a partir de estados de cuenta, cobro de membresías, talleres "+L("Conexión 180","https://www.instagram.com/p/DaGVMIxEdIf/")+", rifa pro fondos y "+L("portal de transparencia financiera",PJ+"portal-180dc/")+".",
    "Consultoría para la ONG "+L("Sálvame Pucallpa","https://www.instagram.com/salvamepucallpa/")+": empresas prospecto, propuesta de valor y estrategia de recaudación."]),
  ("ID-One","Responsable de Finanzas y Modelo de Negocio · ago. 2026 - presente",["Startup B2B de verificación de identidad; costo unitario por verificación y modelo de negocio. Programa de incubación NEXPRO 2026-2 (NEXUM, CIDE PUCP)."]),
  (L("Rikuy Salud",PJ+"rikuy-salud/"),"Cofundadora · 2026",["Idea de app para orientar a pacientes en el sistema de salud público peruano. Laboratorio de Emprendimientos 2026, EQUIPU PUCP. Equipo de cinco personas."]),
 ]),
 ("Reconocimientos","inv",[("Premios y puestos","",[
    "2026 · Bloomberg Global Trading Challenge: puesto 31 de 3,292 equipos en el mundo y 2.º lugar en Latinoamérica (equipo ALPHA HORIZON, PUCP).",
    "2026 · Reto RSU PUCP: equipo ganador (Ruway Sinergia, iniciativa Criando en Comunidad).",
    "2025 · Finalista global (top 5), Project Green Challenge, "+L("Turning Green","https://turninggreen.org/")+".",
    "2025 · Primer puesto (1/87), Seminario de Tesis 1, PUCP. Nota 18.","2025 · Primer puesto (1/44), Laboratorio de Programación: R y Python, PUCP. Nota 18.",
    "2024 · Primer puesto (1/14), Laboratorio de Escritura Académica, PUCP. Nota 17."])]),
 ("Trabajo de campo y voluntariado","datos",[("Campo y comunidad","",[
    "Universitarios sin Fronteras, Comisión de Investigación. Levantamiento de datos socioeconómicos en el torrente de Quirio, Chosica (ago. - nov. 2025): encuestas en KoboToolbox, recolección en campo y chequeos de consistencia y de cumplimiento de la aleatorización.",
    "RSU PUCP. Taller de informática para adultos mayores (UNEX), 2025-2.",
    "RSU PUCP. Mediación cultural de la exposición Mujeres 100 PUCP (8M), mar. 2025."])]),
 ("Cursos y habilidades","ia",[("Cursos y certificados","",[
    "Excel Avanzado: Macros, INFOPUCP, feb. 2025, 24 h, nota 20.","Taller de Programación en Economía Experimental, LEEX-PUCP, E2LabUP y CREE-UDEP, feb. - mar. 2025, 25 h.","Taller de Programación en Stata aplicado a CCSS, Q-LAB PUCP, 2025-1, 10 h."]),
   ("Habilidades","",[
    "Datos: Stata (avanzado), R (tidyverse, Shiny, Quarto), Python (pandas, geopandas), SQL, Excel/VBA, Google Apps Script.","Métodos: RCT, DiD, IV, RDD, control sintético, logit multinomial con panel (Mundlak), ML supervisado y no supervisado, series de tiempo, análisis cualitativo.",
    "Campo: SurveyCTO, KoboToolbox, auditorías y controles de calidad de encuestas.","Reporte: LaTeX/Beamer/Overleaf, Quarto, git, GitHub Actions, Claude Code con skills y MCP.","Idiomas: español nativo; inglés intermedio."])]),
    ]

def cv():
    PJ = "/proyectos/"
    datos = cv_es(PJ) if LANG == "es" else EN.cv_bloques(PJ, None)
    c = f'<section class="interior tipo-datos"><h1>CV</h1><p class="ppregunta">{e(BIOT())}</p><div class="pills"><a class="pill pill-fuerte" href="{CV_PDF}">{U("cv_bajar")}</a></div></section><div class="cv">' + "".join(bloque(*b) for b in datos) + "</div>"
    return pagina("/cv/", "CV", c)

def localizar(h):
    """En ingles, los links internos apuntan a /en/ salvo el selector de idioma, imagenes y archivos."""
    if LANG == "es":
        return h
    h = re.sub(r'(<a (?![^>]*data-fijo)[^>]*href=")/(proyectos/|publicaciones/|cv/|#|")', lambda m: m.group(1) + "/en/" + m.group(2), h)
    return h

def escribir(ruta, contenido):
    base = DOCS if LANG == "es" else os.path.join(DOCS, "en")
    p = os.path.join(base, ruta.strip("/")) if ruta.endswith(".html") else os.path.join(base, ruta.strip("/"), "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(localizar(contenido))

for d in ("proyectos", "en"):
    if os.path.isdir(os.path.join(DOCS, d)):
        shutil.rmtree(os.path.join(DOCS, d))
for LANG in ("es", "en"):
    escribir("/", inicio())
    for i, p in enumerate(PROYECTOS):
        escribir(f'/proyectos/{p["slug"]}/', proyecto(p, i))
    escribir("/publicaciones/", publicaciones())
    escribir("/cv/", cv())
LANG = "es"
escribir("/404.html", pagina("/404.html", "Página no encontrada", f'<section class="interior tipo-inv"><h1>{U("no_existe")}</h1><div class="pills"><a class="pill pill-fuerte" href="/">{U("volver")}</a></div></section>'))
open(os.path.join(DOCS, ".nojekyll"), "w").close()
print("Sitio generado en", DOCS, "con", len(PROYECTOS), "proyectos en español e inglés")
