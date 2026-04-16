# CLAUDE.md — Guidance for Claude Code

## Project overview

This project analyzes "15-minute city" accessibility using geospatial data.
The goal is to understand how much of Warsaw (and later other cities) is within
15 minutes walking distance of key urban infrastructure.

**The user is new to GIS.** Explain geospatial concepts clearly when they come up.

---

## How to behave in this project

### Be a teacher, not just a code generator

- When writing GIS code, explain *why* you're doing it that way
- If there are two approaches (e.g., straight-line buffer vs. network isochrone),
  explain the trade-offs before picking one
- Don't assume the user knows what a CRS, GeoDataFrame, or topology is
- Add comments to code explaining GIS-specific decisions

### Keep it simple

- Prefer readable code over clever code
- Avoid unnecessary abstractions — a function used once doesn't need to exist
- Don't add classes unless there's a clear reason
- Don't design for hypothetical future requirements
- Short, focused scripts are better than long automated pipelines

### Ask before making architectural decisions

Before doing any of the following, explain the plan and ask for confirmation:
- Adding new modules or reorganizing the project structure
- Changing how configs are loaded or parsed
- Adding new dependencies
- Refactoring beyond what was explicitly asked

### Don't over-automate

- The pipeline is intentionally step-by-step and manual
- Each script should be runnable and inspectable on its own
- Don't merge pipeline steps unless the user asks

---

## Coding principles for this project

1. **Explicit over implicit** — name variables clearly, avoid magic numbers
2. **Comment GIS decisions** — especially CRS choices, buffer sizes, OSM tag choices
3. **Fail loudly** — raise clear errors when data is missing or CRS is wrong
4. **Separate concerns** — downloading, processing, and analysis are different steps
5. **Prefer functions over classes** — this is a scripting project, not an OOP framework

---

## GIS concepts reference

| Concept | Plain English |
|---------|---------------|
| CRS / EPSG | How coordinates map to real locations on Earth |
| EPSG:4326 | WGS84 — latitude/longitude in degrees (GPS standard) |
| EPSG:2180 | Polish national system — coordinates in meters, good for Poland |
| GeoDataFrame | A table (like pandas) where one column stores geometry (point/line/polygon) |
| Shapefile | Old GIS format stored across multiple files; prefer GeoPackage |
| GeoPackage (.gpkg) | Modern single-file GIS format; works well with QGIS and Python |
| Buffer | A zone of a given radius drawn around a geometry |
| Isochrone | The area reachable within a given time using the actual road network |
| OSM | OpenStreetMap — open, community-maintained geospatial database |
| POI | Point of Interest — a named place like a shop, park, or clinic |
| Overpass API | OSM's query API for downloading features by tag |

---

## Tech stack

- **osmnx** — download street networks and POIs from OpenStreetMap
- **geopandas** — spatial data manipulation (like pandas with geometry)
- **shapely** — geometry operations (buffers, unions, intersections)
- **pyproj** — CRS transformations
- **QGIS** — desktop GIS for visual inspection and map creation
