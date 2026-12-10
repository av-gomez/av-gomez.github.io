# Genera el sitio estático en docs/. Uso: python sitio.py
# Estructura: portada corta + páginas Research, Research experience, Data & code, Contact. Inglés.
import hashlib, html, os, shutil

BASE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(BASE, "docs")
SITE = "https://av-gomez.github.io"
NOMBRE = "Amanda Gomez Flores"
CORREO = "amanda.gomez@pucp.edu.pe"
GITHUB = "https://github.com/av-gomez"
LINKEDIN = "https://www.linkedin.com/in/amanda-gomez-flores"
CV = "/files/CV_Amanda_Gomez_Flores.pdf"
e = html.escape
CSS_V = hashlib.md5(open(os.path.join(DOCS, "estilos.css"), "rb").read()).hexdigest()[:8]
ABSTRACT = open(os.path.join(BASE, "resumen_tesis_en.txt"), encoding="utf-8").read().strip()

def a(texto, url):
    ext = ' target="_blank" rel="noopener"' if url.startswith("http") else ""
    return f'<a href="{url}"{ext}>{texto}</a>'

def pagina(ruta, titulo, cuerpo, portada=False):
    full = NOMBRE if portada else f"{titulo} | {NOMBRE}"
    volver = "" if portada else f'<p class="volver">{a("← " + NOMBRE, "/")}</p>\n<h1>{e(titulo)}</h1>\n'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="Amanda Gomez Flores. Economics, PUCP. Research Intern, IPA Peru. Impact evaluation, survey data and applied econometrics.">
<meta property="og:title" content="{e(full)}">
<meta property="og:image" content="{SITE}/images/foto-academica.jpg">
<meta property="og:url" content="{SITE}{ruta}">
<link rel="icon" href="/images/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/estilos.css?v={CSS_V}">
</head>
<body>
<main>
{volver}{cuerpo}
</main>
</body>
</html>
'''

# ---------- Portada ----------
INICIO = f'''<div class="portada">
  <div class="texto">
    <h1 class="nombre">{NOMBRE}</h1>
    <p class="afiliacion">Department of Economics<br>Pontificia Universidad Católica del Perú (PUCP)</p>
    <p>Final-year Economics student at PUCP (graduating March 2027) and Research Intern at {a("Innovations for Poverty Action (IPA) Peru", "https://poverty-action.org/peru")}.</p>
    <p>I work on impact evaluations, survey data cleaning and quality control, and applied econometrics with Peruvian microdata, mainly in health, education and social policy.</p>
    <p>I am also completing a Specialization Diploma in Data Science for Social Sciences and Public Management at {a("Q-LAB PUCP", "https://qlab.pucp.edu.pe/")}. My thesis, advised by Pedro Francke, studies how Peruvians choose a health provider when they get sick.</p>
    <ul class="menu">
      <li>{a("Work experience", "/experience/")}</li>
      <li>{a("My research", "/research/")}</li>
      <li>{a("Data &amp; code", "/data/")}</li>
    </ul>
    <p class="otro">Other</p>
    <ul class="menu">
      <li>{a("Contact information", "/contact/")}</li>
      <li>{a("CV", CV)}</li>
    </ul>
  </div>
  <img class="foto" src="/images/foto-academica.jpg" alt="{NOMBRE}">
</div>'''

# ---------- Research ----------
RESEARCH = f'''<p class="intro">My own work: my undergraduate thesis and other writing.</p>
<h2>Work in progress</h2>
<div class="item">
  <p class="titulo">Determinants of Health Provider Choice during an Illness Episode: Evidence from the ENAHO Panel (2022-2024)</p>
  <p class="meta">Undergraduate thesis, PUCP. Advisor: Pedro Francke. In Spanish.</p>
  <details><summary>Abstract</summary><p>{e(ABSTRACT)}</p></details>
</div>

<h2>Other writing</h2>
<div class="item">
  <p class="titulo">{a("El tiempo que nos falta: Pobreza de tiempo, género y el rol pendiente de las políticas públicas en el Perú", "https://lespucp.wixsite.com/laboratorio-de-estud/post/el-tiempo-que-nos-falta-pobreza-de-tiempo-g%C3%A9nero-y-el-rol-pendiente-de-las-pol%C3%ADticas-p%C3%BAblicas-en-e")}</p>
  <p class="meta">With Maximarth Ybañez. Social Studies Lab (LES) blog, PUCP, 2025. In Spanish.</p>
</div>
<div class="item">
  <p class="titulo">Determinants of the Use of Formal Health Services among Older Adults in Peru</p>
  <p class="meta">Working paper, 2025. In Spanish.</p>
</div>
'''

# ---------- Research experience ----------
def puesto(org, cargo, fechas, items):
    li = "".join(f"<li>{x}</li>" for x in items)
    return f'<div class="item"><p class="titulo">{org}</p><p class="meta">{cargo} · {fechas}</p><ul>{li}</ul></div>'

EXPERIENCE = '<p class="intro">Positions where I support other researchers\' projects, as a research intern and research assistant.</p>' + "".join([
  puesto(a("Innovations for Poverty Action (IPA) Peru", "https://poverty-action.org/peru"), "Research Intern", "Aug. 2026 - present", [
    f'{a("Eligiendo mi Camino", "https://www.worldbank.org/en/country/peru/brief/eligiendo-mi-camino")} (World Bank): experimental evaluation of AI tutors in 105 Lima schools. Audit data cleaning in Stata, field tracker and progress dashboard, enumerator training, and organization of 152 qualitative audio files.',
    "Survey of bilingual-school teachers (IDB; Peru, Ecuador, Guatemala and Suriname): adapted the Stata cleaning pipeline to add Peru, with a regression test for the other countries; about 19,000 surveys from SurveyCTO; R Shiny dashboard for Peru's Ministry of Education.",
    "RCT of cash grants for 1,670 Venezuelan migrant entrepreneurs (Save the Children): replicated and updated results tables in LaTeX, including heterogeneous effects (GenDML); consistency checks on a pipeline of about 250 do-files.",
    "Literature reviews for a housing-subsidy evaluation (22 studies) and a Jacobs Foundation proposal (32 papers); qualitative fieldwork on human trafficking with municipal security staff.",
  ]),
  puesto("Department of Economics, PUCP", "Research Assistant to Isabel Guerrero and Fabiola Alba-Vivar", "Mar. 2026 - Dec. 2026", [
    "Urban mobility and academic performance: built a panel dataset from university administrative records; geocoding with Python and the Google API; maps and presentations.",
    "Quality-of-life plans and community well-being (Rubiños and Guerrero): health and education analysis with RENIPRESS, acute infection (IRA/EDA), public spending and school census data.",
    f'Luxembourg Income Study: audit of 118 variables in 1,060 datasets from 54 countries and a {a("variable availability dashboard", "https://lis.amandavalery.workers.dev/")}.',
  ]),
  puesto("Department of Economics, PUCP", "Research Assistant to Pedro Francke", "Dec. 2025 - Mar. 2026", [
    "Stata analysis, figures and regression tables, and journal submission support for two published articles:",
    a("Persistent inequalities in adolescent motherhood in Peru (1981-2017)", "https://www.sciencedirect.com/science/article/pii/S2352827326000273") + ". Francke, Huaroto, Vivas and Mendoza. <em>SSM - Population Health</em>.",
    a("Mortalidad de la niñez indígena en la selva peruana: factores asociados y discriminación", "https://revistasinvestigacion.unmsm.edu.pe/index.php/anales/article/view/32769") + ". Francke, Huaroto and Vivas. <em>Anales de la Facultad de Medicina</em>, UNMSM.",
    "Intersectionality analysis with national census microdata.",
  ]),
  puesto("Universitarios sin Fronteras", "Field Researcher", "Aug. 2025 - Nov. 2025", [
    "Household survey in a landslide-risk area (Quirio, Chosica): KoboToolbox programming, field data collection, and consistency and randomization-compliance checks.",
  ]),
])

# ---------- Data & code ----------
def proyecto(titulo, texto, links):
    l = " · ".join(a(n, u) for n, u in links)
    return f'<div class="item"><p class="titulo">{titulo}</p><p>{texto}</p><p class="enlaces">{l}</p></div>'

DATA = "<p class=\"intro\">My own data projects: pipelines, dashboards and tools. All code is on " + a("GitHub", GITHUB) + ".</p>" + "".join([
  proyecto("Chacra Clara: satellite screening of coffee and cocoa plots",
    "Streamlit app that checks each plot against open forest-loss data to support EU deforestation-regulation due diligence for small Peruvian producers. Final project, Q-LAB PUCP Data Science Diploma (2026).",
    [("Demo", "https://chacra-clara.streamlit.app"), ("Code", "https://github.com/av-gomez/chacra-clara")]),
  proyecto("Replicating official poverty from ENAHO 2024",
    "Cleaning and validation workflow for Peru's household survey. Obtained 27.58% monetary poverty, against INEI's official 27.6%, with the same 108,664 residents.",
    [("Code", "https://github.com/av-gomez/skills-enaho")]),
  proyecto("Official Central Bank data for AI assistants",
    "Python MCP server connecting an AI model to 17,167 Central Bank of Peru series. In a 10-question test: 10/10 correct answers with the server, 0/10 without it.",
    [("Code", "https://github.com/av-gomez/mcp-bcrp"), ("Report", "https://github.com/av-gomez/mcp-bcrp/blob/master/informe.md")]),
  proyecto("Where do Peruvians get health care?",
    "Dashboard of Peru's health facility registry (MINSA) merged with the 2017 Census: 34 of 55 level III hospitals are in Lima and Callao, where 35.7% of the population lives.",
    [("Dashboard", "https://av-gomez.github.io/salud-peru-ipress/web/"), ("Code", "https://github.com/av-gomez/salud-peru-ipress")]),
  proyecto("Peru's October 2026 forest fires",
    "Report with VIIRS, Sentinel-2 and WorldPop data. I was also one of 32 students who built the open " + a("Peru Wildfire Monitor", "https://alexanderquispe.github.io/incendios-peru/") + ".",
    [("Code and report", "https://github.com/av-gomez/incendios-peru-2026")]),
])

# ---------- Contact ----------
CONTACT = f'''<p>Email: {a(CORREO, "mailto:" + CORREO)}</p>
<p>LinkedIn: {a("amanda-gomez-flores", LINKEDIN)}</p>
<p>GitHub: {a("av-gomez", GITHUB)}</p>
<p>Lima, Peru</p>'''

def escribir(ruta, contenido):
    p = os.path.join(DOCS, ruta.strip("/"), "index.html") if not ruta.endswith(".html") else os.path.join(DOCS, ruta.strip("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(contenido)

# Borra las páginas del diseño anterior
for d in ("proyectos", "en", "publicaciones", "cv"):
    shutil.rmtree(os.path.join(DOCS, d), ignore_errors=True)

escribir("/", pagina("/", NOMBRE, INICIO, portada=True))
escribir("/research/", pagina("/research/", "My research", RESEARCH))
escribir("/experience/", pagina("/experience/", "Work experience", EXPERIENCE))
escribir("/data/", pagina("/data/", "Data & code", DATA))
escribir("/contact/", pagina("/contact/", "Contact information", CONTACT))
escribir("/404.html", pagina("/404.html", "Page not found", f'<p>{a("Go to the home page", "/")}</p>'))
open(os.path.join(DOCS, ".nojekyll"), "w").close()
print("Sitio generado en", DOCS)
