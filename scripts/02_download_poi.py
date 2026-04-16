"""
02_download_poi.py
------------------
Step 2: Download Points of Interest (POIs) within Warsaw from OpenStreetMap.

What this script does:
  - Reads the Warsaw boundary downloaded in step 01
  - For each category defined in configs/categories.yaml, queries OSM
    for matching features inside the boundary
  - Saves results to data/raw/warsaw/ as GeoPackage files

How OSM querying works:
  OpenStreetMap tags features with key=value pairs.
  Example: amenity=pharmacy marks a pharmacy.
  osmnx.features_from_polygon() accepts a polygon and a tag filter,
  and returns all matching features as a GeoDataFrame.

  Tag filter format for osmnx:
    {"amenity": ["pharmacy", "clinic"]}
    {"leisure": True}  # True means "any value for this key"

Data quality note:
  OSM coverage in Warsaw is generally excellent for urban POIs,
  but some features may be missing or tagged inconsistently.
  Always do a visual check in QGIS after downloading.

Output files:
  data/raw/warsaw/poi_shops.gpkg
  data/raw/warsaw/poi_pharmacies.gpkg
  data/raw/warsaw/poi_parks.gpkg
  data/raw/warsaw/poi_public_transport.gpkg
  data/raw/warsaw/poi_clinics.gpkg
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import osmnx as ox

from geocity.config import load_city_config, load_categories, load_project_config
from geocity.io import read_geodata, write_geodata
from geocity.poi import to_points


def build_osm_tag_filter(osm_tags: list[dict]) -> dict:
    """
    Convert the tag list from categories.yaml into the dict format osmnx expects.

    Input (from YAML):
      [{"key": "amenity", "values": ["pharmacy"]},
       {"key": "shop", "values": ["supermarket", "convenience"]}]

    Output (for osmnx):
      {"amenity": ["pharmacy"], "shop": ["supermarket", "convenience"]}

    TODO: Implement this conversion.
          Note: if two rules share the same key, merge their value lists.
    """
    raise NotImplementedError("TODO: implement build_osm_tag_filter")


def main():
    # -------------------------
    # 1. Load configuration
    # -------------------------
    project = load_project_config()
    city = load_city_config("warsaw")
    categories = load_categories()

    city_name = city["city"]["name"].lower()
    raw_dir = Path(project["paths"]["data_raw"]) / city_name

    print(f"City: {city_name}")
    print(f"Categories: {list(categories['categories'].keys())}")

    # -------------------------
    # 2. Load the city boundary (from step 01)
    # -------------------------
    # TODO: Load the boundary saved in the previous step:
    #   boundary_path = raw_dir / "boundary.gpkg"
    #   boundary_gdf = read_geodata(boundary_path)
    #
    # osmnx needs a shapely Polygon object, not a GeoDataFrame:
    #   boundary_polygon = boundary_gdf.geometry.iloc[0]
    #
    # If the boundary has multiple polygons (multipolygon), use:
    #   boundary_polygon = boundary_gdf.geometry.unary_union

    # -------------------------
    # 3. Download POIs for each category
    # -------------------------
    # TODO: Loop through categories["categories"].items()
    # For each category:
    #
    #   a) Build the OSM tag filter:
    #      tag_filter = build_osm_tag_filter(cat_config["osm_tags"])
    #
    #   b) Query OSM:
    #      gdf = ox.features_from_polygon(boundary_polygon, tags=tag_filter)
    #      Note: this returns a GeoDataFrame with mixed geometry types
    #
    #   c) Convert to points:
    #      from geocity.poi import to_points
    #      gdf_points = to_points(gdf)
    #
    #   d) Keep only useful columns (optional but cleaner):
    #      useful = ["geometry", "name", "category"]  # + any OSM tags you want
    #
    #   e) Save:
    #      output_path = raw_dir / f"poi_{category_name}.gpkg"
    #      write_geodata(gdf_points, output_path, layer=category_name)
    #
    # Tip: wrap the query in try/except — some categories may return no results

    print("\nTODO: implement POI download loop (see comments above)")


if __name__ == "__main__":
    main()
