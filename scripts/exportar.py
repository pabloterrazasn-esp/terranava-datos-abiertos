#!/usr/bin/env python3
"""Exporta las tablas abiertas de la base de TerraNava a CSV y Parquet.

Solo se exportan las tablas cuya fuente permite redistribuir los datos. Cada tabla
lleva su fuente y su licencia en catalogo.csv.
Uso:  python3 scripts/exportar.py RUTA/terranava.duckdb
"""
import csv
import sys
from pathlib import Path

import duckdb

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"

CC_BY = "CC BY 4.0"
COPERNICUS = "Licencia Copernicus (uso libre con atribución)"
NASA = "Datos abiertos NASA (sin restricciones de uso)"
HYDROSHEDS = "Licencia HydroSHEDS (uso libre con atribución)"
ODBL = "ODbL 1.0 (OpenStreetMap)"
PROPIO = "CC BY 4.0 (elaboración TerraNava)"

# tabla: (carpeta, fuente, licencia, columnas a quitar)
TABLAS = {
    # Índices calculados por TerraNava
    "ivh_municipios": ("indices", "TerraNava, IVH v4.1", PROPIO, []),
    "ivh_v4_componentes": ("indices", "TerraNava, IVH v4.1 (componentes)", PROPIO, []),
    "spi_mensual": ("indices", "TerraNava, SPI a partir de CHIRPS v2.0", PROPIO, []),
    "spei_mensual": ("indices", "TerraNava, SPEI a partir de CHIRPS v2.0 y ERA5-Land", PROPIO, []),
    "drought_indices_mensual": ("indices", "TerraNava, índices de sequía a partir de CHIRPS y ERA5-Land", PROPIO, []),
    "etp_fao56_mensual": ("indices", "TerraNava, ET0 FAO-56 a partir de ERA5-Land", PROPIO, []),
    # Clima
    "chirps_mensual": ("clima", "CHIRPS v2.0, Climate Hazards Center (UCSB)", CC_BY, []),
    "era5land_mensual": ("clima", "ERA5-Land, ECMWF / Copernicus C3S", COPERNICUS, []),
    "seas5_pronostico": ("clima", "SEAS5, ECMWF / Copernicus C3S", COPERNICUS, []),
    "seas5_retro_clima": ("clima", "SEAS5 (retroprevisiones), ECMWF / Copernicus C3S", COPERNICUS, []),
    "terraclimate_mensual": ("clima", "TerraClimate, Universidad de Idaho", "CC0 1.0", []),
    "nasa_power_mensual": ("clima", "NASA POWER", NASA, []),
    "open_meteo_mensual": ("clima", "Open-Meteo (ERA5 / ERA5-Land)", CC_BY, []),
    "clima_satelital": ("clima", "Open-Meteo (ERA5)", CC_BY, []),
    "cmip6_proyecciones": ("clima", "CMIP6 SSP2-4.5 (ESGF)", CC_BY, []),
    # Agua e hidrología
    "glofas_caudal_bolivia": ("agua", "GloFAS v4.0, Copernicus CEMS", CC_BY, []),
    "grace_fo_mensual": ("agua", "GRACE-FO JPL Mascons RL06.3, NASA", NASA, []),
    "jrc_occurrence_bolivia": ("agua", "JRC Global Surface Water v1.4 (Pekel et al., 2016)", CC_BY, []),
    "jrc_occurrence_municipios": ("agua", "JRC Global Surface Water v1.4 (Pekel et al., 2016)", CC_BY, []),
    "jrc_transitions_bolivia": ("agua", "JRC Global Surface Water v1.4 (Pekel et al., 2016)", CC_BY, []),
    "surface_water": ("agua", "JRC Global Surface Water v1.4 (Pekel et al., 2016)", CC_BY, []),
    "copernicus_sentinel3_olci_cuerpos_agua": ("agua", "Sentinel-3 OLCI, Copernicus", COPERNICUS, []),
    "wri_aqueduct_bolivia_baseline_annual": ("agua", "WRI Aqueduct 4.0", CC_BY, []),
    "wri_aqueduct_municipios": ("agua", "WRI Aqueduct 4.0", CC_BY, []),
    "hydrobasins_bolivia": ("agua", "HydroBASINS v1 (HydroSHEDS)", HYDROSHEDS, []),
    "hydrorivers_bolivia": ("agua", "HydroRIVERS v1 (HydroSHEDS)", HYDROSHEDS, []),
    "cuencas_bolivia": ("agua", "HydroBASINS v1 (HydroSHEDS)", HYDROSHEDS, []),
    "rios_tarija": ("agua", "HydroRIVERS v1 (HydroSHEDS)", HYDROSHEDS, []),
    "worldbank_agua_anual": ("agua", "Banco Mundial, Open Data", CC_BY, []),
    "worldbank_agua_larga": ("agua", "Banco Mundial, Open Data", CC_BY, []),
    # Tierra y vegetación
    "copernicus_fapar_bolivia": ("tierra", "Copernicus GDO, anomalía de FAPAR", CC_BY, []),
    "copernicus_sentinel3_lst_municipios": ("tierra", "Sentinel-3 SLSTR, Copernicus", COPERNICUS, []),
    "esa_worldcover_bolivia": ("tierra", "ESA WorldCover v200 (2021)", CC_BY, []),
    "hansen_forest_loss": ("tierra", "Hansen et al., Global Forest Change v1.11", CC_BY, []),
    # Población y economía
    "worldpop_densidad": ("poblacion", "WorldPop", CC_BY, []),
    "worldbank_bolivia": ("poblacion", "Banco Mundial, Open Data", CC_BY, []),
    "worldbank_bolivia_anual": ("poblacion", "Banco Mundial, Open Data", CC_BY, []),
    # OpenStreetMap: licencia propia (ODbL), carpeta aparte
    "osm_agua_infraestructura": ("openstreetmap", "OpenStreetMap", ODBL, []),
    "osm_embalses_bolivia": ("openstreetmap", "OpenStreetMap", ODBL, []),
    # Claves territoriales, sin los límites de GADM (que no se pueden redistribuir)
    "territorios": ("referencia", "Códigos y nombres de municipios (INE Bolivia); límites no incluidos", PROPIO,
                    ["geometry_wkt"]),
    "fuentes_datos": ("referencia", "TerraNava, registro de fuentes", PROPIO, []),
}


def main(ruta_db):
    con = duckdb.connect(ruta_db, read_only=True)
    filas_catalogo = []
    for tabla, (carpeta, fuente, licencia, quitar) in TABLAS.items():
        cols = [r[0] for r in con.execute(f'DESCRIBE "{tabla}"').fetchall() if r[0] not in quitar]
        sel = ", ".join(f'"{c}"' for c in cols)
        destino = DATOS / carpeta
        destino.mkdir(parents=True, exist_ok=True)
        consulta = f'SELECT {sel} FROM "{tabla}"'
        con.execute(f"COPY ({consulta}) TO '{destino / (tabla + '.csv')}' (HEADER, DELIMITER ',')")
        con.execute(f"COPY ({consulta}) TO '{destino / (tabla + '.parquet')}' (FORMAT PARQUET)")
        n = con.execute(f'SELECT count(*) FROM "{tabla}"').fetchone()[0]
        filas_catalogo.append([f"{carpeta}/{tabla}", n, len(cols), fuente, licencia])
        print(f"{carpeta}/{tabla}: {n} filas")
    with open(RAIZ / "catalogo.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["tabla", "filas", "columnas", "fuente", "licencia"])
        w.writerows(filas_catalogo)


if __name__ == "__main__":
    main(sys.argv[1])
