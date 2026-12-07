# TerraNava · Datos abiertos de agua y clima de Bolivia

Datos sobre agua, clima, sequía y territorio de los 343 municipios y 9 departamentos de Bolivia,
reunidos y calculados por el proyecto TerraNava. Se publican para que cualquiera pueda usarlos:
estudiantes, gobiernos municipales, investigadores y periodistas.

Cada tabla está en dos formatos dentro de `datos/`:

- **CSV** (se abre con Excel, LibreOffice o cualquier programa)
- **Parquet** (para Python, R o DuckDB)

La lista completa de tablas, con su fuente, su licencia y su número de filas, está en
[`catalogo.csv`](catalogo.csv).

## Qué hay

| Carpeta | Contenido |
|---|---|
| `datos/indices/` | Índice de Vulnerabilidad Hídrica (IVH v4.1) por municipio y sus componentes; índices de sequía SPI y SPEI; evapotranspiración de referencia (FAO-56) |
| `datos/clima/` | Lluvia (CHIRPS), reanálisis ERA5-Land, TerraClimate, NASA POWER, Open-Meteo, pronóstico estacional SEAS5 y proyecciones CMIP6 |
| `datos/agua/` | Caudales de GloFAS, almacenamiento de agua (GRACE-FO), agua superficial (JRC), riesgo hídrico (WRI Aqueduct), cuencas y ríos (HydroSHEDS), indicadores de agua del Banco Mundial |
| `datos/tierra/` | Estrés de la vegetación (FAPAR), temperatura de superficie (Sentinel-3), cobertura del suelo (ESA WorldCover), pérdida de bosque (Hansen) |
| `datos/poblacion/` | Densidad de población (WorldPop) e indicadores del Banco Mundial |
| `datos/openstreetmap/` | Infraestructura hídrica y embalses de OpenStreetMap (licencia ODbL, ver abajo) |
| `datos/referencia/` | Códigos y nombres de los municipios, y el registro de fuentes |

Los municipios se unen entre tablas con `cod_territorio` o con los nombres normalizados
(`dep_norm`, `mun_norm`). La tabla `datos/referencia/territorios` tiene los códigos, nombres,
coordenadas del centro y superficie de cada municipio.

## Sobre el IVH

El Índice de Vulnerabilidad Hídrica (0–100) combina clima y sequía, acceso a agua segura,
desastres, vulnerabilidad social y estado hídrico. Los datos de esta publicación corresponden a la
**versión 4.1** (cálculo del 22 de octubre de 2026), que corrige los errores encontrados en la
auditoría de la versión 4.0. Si usó la versión 4.0, conviene pasarse a esta.

## Licencias

- **Datos calculados por TerraNava** (IVH, SPI, SPEI, ET0, registro de fuentes): CC BY 4.0.
  Puede usarlos, cambiarlos y redistribuirlos, también con fines comerciales, citando la fuente.
- **Datos de terceros**: conservan la licencia de su fuente, indicada tabla por tabla en
  `catalogo.csv` (CC BY 4.0, CC0, licencia Copernicus, datos abiertos de la NASA o licencia
  HydroSHEDS). Al usarlos, cite también la fuente original.
- **OpenStreetMap** (`datos/openstreetmap/`): © colaboradores de OpenStreetMap, bajo licencia
  ODbL 1.0. Si redistribuye una base de datos derivada de estas tablas, debe hacerlo con la
  misma licencia.
- **Código** (`scripts/`): licencia MIT.

## Qué no se incluye y por qué

Algunas tablas de la base de TerraNava no se publican aquí porque su fuente no permite
redistribuirlas, o porque todavía no se ha confirmado que lo permita:

- límites municipales de GADM (no se pueden redistribuir);
- estaciones meteorológicas GSOD de la NOAA (los datos de fuera de EE. UU. tienen restricciones de la OMM);
- FAO AQUASTAT y WWF Water Risk Filter (licencias no comerciales);
- registros de especies de GBIF (cada registro tiene su propia licencia);
- censo, encuestas e indicadores del INE, del SNIS (salud) y del Órgano Electoral Plurinacional;
- datos de SENAMHI, DesInventar, WGMS y estadísticas de elevación SRTM (CGIAR-CSI);
- índices experimentales de TerraNava que no se han revisado (versiones anteriores del IVH, pronósticos y VESI).

Estos datos se pueden obtener directamente de sus fuentes, que están en
`datos/referencia/fuentes_datos`.

## Cómo citar

Terrazas Nava, P. A. (2026). *TerraNava · Datos abiertos de agua y clima de Bolivia* [Conjunto de
datos]. GitHub. https://github.com/pabloterrazasn-esp/terranava-datos-abiertos

Para el método del IVH, cite también: Terrazas Nava, P. A. (2026). *Índice de Vulnerabilidad
Hídrica (IVH)*. Zenodo. https://doi.org/10.5281/zenodo.21752688

## Estado del proyecto

TerraNava está en pausa desde diciembre de 2026. Estos datos no se actualizan de forma automática.
Contacto: contacto@terranava.org

---

**English summary.** Open water, climate and drought data for Bolivia's 343 municipalities,
including the Water Vulnerability Index (IVH v4.1), SPI/SPEI drought indices and curated
third-party datasets. CSV and Parquet in `datos/`; sources and licences per table in
`catalogo.csv`. TerraNava-computed data are CC BY 4.0; third-party data keep their original licences;
OpenStreetMap tables are ODbL 1.0. The project is paused and the data are not updated automatically.
