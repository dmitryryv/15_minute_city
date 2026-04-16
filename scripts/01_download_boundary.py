"""
01_download_boundary.py
-----------------------
Step 1: Download the administrative boundary of Warsaw from OpenStreetMap.

What this script does:
  - Fetches the city boundary polygon from OSM using the relation ID
  - Saves it as a GeoPackage file for use in later pipeline steps

Why we need the boundary:
  - Defines our study area — everything outside is ignored
  - Used in step 2 to clip POI queries to Warsaw only
  - Used in step 3 to clip the street network to Warsaw only
  - Later: used to compute what % of Warsaw has good accessibility

Library used: osmnx
  osmnx is a Python library that wraps the OpenStreetMap Overpass API.
  It handles the HTTP requests, rate limiting, and parsing for you.
  Docs: https://osmnx.readthedocs.io/

Output file:
  data/raw/warsaw/boundary.gpkg  (layer: "boundary")
"""

import sys
from pathlib import Path

# Make the src/ directory importable without installing the package
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import osmnx as ox

from geocity.config import load_city_config, load_project_config
from geocity.io import write_geodata


def main():
    # -------------------------
    # 1. Load configuration
    # -------------------------
    project = load_project_config()
    city = load_city_config("warsaw")

    city_name = city["city"]["name"]
    osm_relation_id = city["city"]["osm_relation_id"]

    output_path = (
        Path(project["paths"]["data_raw"])
        / city_name.lower()
        / "boundary.gpkg"
    )

    print(f"City: {city_name}")
    print(f"OSM Relation ID: {osm_relation_id}")
    print(f"Output: {output_path}")

    # -------------------------
    # 2. Download the boundary polygon
    # -------------------------
    # TODO: Use osmnx to fetch the boundary polygon from OpenStreetMap.
    #
    # Option A — by city name (simple, but may return wrong city if name is ambiguous):
    #   gdf = ox.geocode_to_gdf("Warsaw, Poland")
    #
    # Option B — by OSM relation ID (more precise, recommended):
    #   osmnx accepts a query dict with a "relation" key
    #   gdf = ox.geocode_to_gdf({"relation": str(osm_relation_id)})
    #
    # The result is a GeoDataFrame with one or more polygon rows.
    # osmnx returns data in EPSG:4326 by default.

    # -------------------------
    # 3. Inspect the result
    # -------------------------
    # TODO: Print some basic info to verify the download worked:
    #   print(gdf.crs)          # Should be EPSG:4326
    #   print(gdf.shape)        # (number of rows, number of columns)
    #   print(gdf.geometry.area)  # Area in degrees² — not very meaningful
    #
    # For a more meaningful area, reproject first:
    #   from geocity.crs import ensure_projected
    #   gdf_m = ensure_projected(gdf, city["city"]["crs_projected"])
    #   print(f"Area: {gdf_m.geometry.area.sum() / 1e6:.1f} km²")

    # -------------------------
    # 4. Save to GeoPackage
    # -------------------------
    # TODO: Save the boundary:
    #   write_geodata(gdf, output_path, layer="boundary")
    #
    # After saving, open the file in QGIS to verify it looks correct.
    # Drag the .gpkg file into the QGIS Layers panel.

    print("\nTODO: implement boundary download (see comments above)")


if __name__ == "__main__":
    main()
