# 15-Minute City Accessibility Analysis

Geospatial analysis of urban accessibility — measuring how much of a city is reachable on foot within 15 minutes.

**Starting city:** Warsaw, Poland  
**Data source:** OpenStreetMap  
**Tools:** Python (osmnx, geopandas), QGIS

---

## What is the 15-minute city?

The "15-minute city" is an urban planning concept: all essential services —
shops, parks, healthcare, public transport — should be reachable within a 15-minute
walk from any home. This project measures how well cities meet that standard.

---

## Project structure

```
geotech/
├── configs/           # City and category settings (YAML files)
│   ├── project.yaml   # Global settings and paths
│   ├── categories.yaml # POI types and their OSM tags
│   └── warsaw.yaml    # Warsaw-specific settings (CRS, bbox, OSM ID)
│
├── data/
│   ├── raw/           # Downloaded from OSM — never modified manually
│   ├── interim/       # Intermediate processing outputs
│   └── processed/     # Final analysis-ready data
│
├── notebooks/         # Exploratory Jupyter notebooks
│
├── outputs/
│   ├── maps/          # Exported map images
│   └── tables/        # CSV summaries and statistics
│
├── qgis/
│   ├── projects/      # .qgz QGIS project files
│   └── styles/        # .qml layer style files
│
├── scripts/           # Step-by-step pipeline (run in order)
└── src/geocity/       # Reusable Python modules
```

---

## Pipeline

Run scripts in order from the project root:

| Step | Script | What it does |
|------|--------|--------------|
| 1 | `scripts/01_download_boundary.py` | Download Warsaw administrative boundary |
| 2 | `scripts/02_download_poi.py` | Download POIs (shops, parks, clinics, etc.) |
| 3 | `scripts/03_prepare_network.py` | Download pedestrian street network |
| 4 | _(planned)_ | Build walking isochrones or straight-line buffers |
| 5 | _(planned)_ | Compute accessibility coverage statistics |

---

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run a pipeline step
python scripts/01_download_boundary.py
```

---

## QGIS workflow

Python handles data download and processing. QGIS is used for:

- **Visual inspection** — drag `.gpkg` files from `data/raw/` into QGIS to check they look right
- **Styling layers** — apply styles from `qgis/styles/` to make maps readable
- **QA checks** — visually verify boundaries, POI locations, road network coverage
- **Export maps** — use QGIS Print Layout for publication-quality outputs

---

## Configuration

Edit YAML files in `configs/` to adjust settings without touching Python code:

- `configs/project.yaml` — global paths and settings
- `configs/categories.yaml` — POI categories and OSM tags to query
- `configs/warsaw.yaml` — Warsaw boundary ID, coordinate system, walking parameters

---

## Adding a new city

1. Create `configs/cityname.yaml` (copy `warsaw.yaml` as a template)
2. Find the city's OSM relation ID at openstreetmap.org
3. Choose an appropriate projected CRS for that country
4. Add the city name to the `cities` list in `configs/project.yaml`
