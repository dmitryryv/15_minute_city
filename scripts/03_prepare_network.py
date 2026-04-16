"""
03_prepare_network.py
---------------------
Step 3: Download the pedestrian street network for Warsaw.

What this script does:
  - Downloads the walkable street network for Warsaw from OpenStreetMap
  - Adds travel time to each street segment based on walking speed
  - Saves the network as a GeoPackage (nodes + edges)

Why do we need the street network?
  The "15-minute city" concept is about WALKING TIME, not straight-line distance.
  A park might be 600m away as the crow flies, but if there's a river or highway
  between you and the park, the actual walk could be 2km or more.

  Street network analysis gives realistic travel times by following actual paths.

Two approaches to "15-minute" accessibility:

  Approach 1 — Straight-line buffer (circle on a map)
    - Fast and simple: draw a circle of 1125m radius around each location
    - Use this first to explore the data visually in QGIS
    - Overestimates access because it ignores barriers
    - In QGIS: Vector > Geoprocessing Tools > Buffer

  Approach 2 — Network isochrone (area reachable by walking)
    - Follows actual streets: more realistic
    - Requires this script to first download the network
    - Computed using osmnx + networkx in a later pipeline step
    - More complex but much more accurate

This script handles step 1: downloading and saving the network.
Isochrone computation will be a separate script.

Library: osmnx
  osmnx downloads the street network as a NetworkX graph — a mathematical
  structure of nodes (intersections) and edges (street segments) with
  attributes like length and travel time.

Output files:
  data/raw/warsaw/network_walk.gpkg  (two layers: "nodes" and "edges")
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import osmnx as ox

from geocity.config import load_city_config, load_project_config
from geocity.io import read_geodata, write_geodata


def main():
    # -------------------------
    # 1. Load configuration
    # -------------------------
    project = load_project_config()
    city = load_city_config("warsaw")

    city_name = city["city"]["name"].lower()
    walking_speed_kmh = city["analysis"]["walking_speed_kmh"]
    raw_dir = Path(project["paths"]["data_raw"]) / city_name
    output_path = raw_dir / "network_walk.gpkg"

    print(f"City: {city_name}")
    print(f"Walking speed: {walking_speed_kmh} km/h")
    print(f"Output: {output_path}")

    # -------------------------
    # 2. Load the city boundary (from step 01)
    # -------------------------
    # TODO:
    #   boundary_gdf = read_geodata(raw_dir / "boundary.gpkg")
    #   boundary_polygon = boundary_gdf.geometry.unary_union

    # -------------------------
    # 3. Download the pedestrian street network
    # -------------------------
    # TODO: Download the walking network using osmnx.
    #
    # osmnx.graph_from_polygon() downloads the street network inside a polygon.
    # network_type="walk" filters to pedestrian-accessible streets only
    # (excludes motorways, private roads, etc.).
    #
    #   G = ox.graph_from_polygon(boundary_polygon, network_type="walk")
    #
    # G is a NetworkX MultiDiGraph:
    #   - G.nodes  → intersections and dead ends, with lat/lon coordinates
    #   - G.edges  → street segments, with length in meters
    #
    # For large cities this download can take several minutes.
    # Warsaw has ~100,000+ nodes — expect 5–15 minutes.

    # -------------------------
    # 4. Add travel time to each street segment
    # -------------------------
    # TODO: Annotate each edge with the time it takes to walk it.
    #
    # Walking speed in m/s (osmnx uses meters per second internally):
    #   speed_ms = walking_speed_kmh * 1000 / 3600
    #
    # osmnx helpers:
    #   G = ox.add_edge_speeds(G, fallback=speed_ms)
    #   G = ox.add_edge_travel_times(G)
    #
    # After this, each edge has a "travel_time" attribute in seconds.
    # We'll use this in the isochrone step to find nodes reachable in 15 minutes.

    # -------------------------
    # 5. Convert graph to GeoDataFrames and save
    # -------------------------
    # TODO: osmnx can convert the NetworkX graph to two GeoDataFrames:
    #   nodes, edges = ox.graph_to_gdfs(G)
    #
    # nodes: one row per intersection, geometry = Point
    # edges: one row per street segment, geometry = LineString
    #
    # Save both as layers in one GeoPackage:
    #   write_geodata(nodes, output_path, layer="nodes")
    #   write_geodata(edges, output_path, layer="edges")
    #
    # Open in QGIS to visually verify the network covers the city.
    # Edges (streets) should form a connected web across Warsaw.

    print("\nTODO: implement network download (see comments above)")
    print(f"Estimated download time for Warsaw: 5–15 minutes")


if __name__ == "__main__":
    main()
