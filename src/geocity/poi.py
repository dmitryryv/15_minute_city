"""
poi.py — Point of Interest (POI) filtering and preparation.

POIs are named locations: shops, parks, clinics, bus stops, etc.
This module helps turn raw OSM data into clean, analysis-ready POI tables.

How OSM stores features:
  OSM uses three geometry types:
  - Nodes    → single points (e.g., a pharmacy mapped as a dot)
  - Ways     → lines or polygons (e.g., a park mapped as its boundary)
  - Relations → groups of nodes/ways (e.g., a transit route)

  When we download POIs, we may get a mix of all three.
  For accessibility analysis we need a single point per POI,
  so we convert everything to centroids.

Usage:
  from geocity.poi import to_points, combine_categories

  gdf_points = to_points(gdf_mixed)
  all_pois = combine_categories({"shops": gdf_shops, "parks": gdf_parks})
"""

import geopandas as gpd
import pandas as pd


def to_points(gdf: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
    """
    Convert all geometries in a GeoDataFrame to points (centroids).

    Why?
      OSM parks come as polygons, pharmacies as nodes (already points),
      large supermarkets may be mapped as building polygons.
      For accessibility analysis, we treat each POI as a single point —
      its geometric center.

    Limitation:
      For very large parks, the centroid may be far from any entrance.
      A more accurate approach would use park entrances, but centroid
      is a good approximation for now.

    Args:
        gdf: GeoDataFrame with any mix of geometry types.

    Returns:
        New GeoDataFrame where every geometry is a Point.
    """
    gdf = gdf.copy()
    # .centroid works on Points, Lines, and Polygons — always returns a Point
    gdf["geometry"] = gdf["geometry"].centroid
    return gdf


def add_category_column(gdf: gpd.GeoDataFrame, category_name: str) -> gpd.GeoDataFrame:
    """
    Add a 'category' column to tag each POI with its type.

    This lets us combine multiple categories into one table
    while keeping track of what each row represents.
    """
    gdf = gdf.copy()
    gdf["category"] = category_name
    return gdf


def combine_categories(category_gdfs: dict[str, gpd.GeoDataFrame]) -> gpd.GeoDataFrame:
    """
    Merge multiple category GeoDataFrames into a single table.

    Each input GeoDataFrame gets a 'category' column before merging,
    so you can filter by type later.

    Args:
        category_gdfs: Dict mapping category name to its GeoDataFrame.
                       e.g., {"shops": gdf_shops, "parks": gdf_parks}

    Returns:
        Single GeoDataFrame with all POIs and a 'category' column.
        Empty categories are skipped.

    Example:
        all_pois = combine_categories({
            "shops": gdf_shops,
            "parks": gdf_parks,
            "clinics": gdf_clinics,
        })
        shops_only = all_pois[all_pois["category"] == "shops"]
    """
    if not category_gdfs:
        raise ValueError("No category data provided.")

    tagged = [
        add_category_column(gdf, name)
        for name, gdf in category_gdfs.items()
        if gdf is not None and len(gdf) > 0
    ]

    if not tagged:
        raise ValueError("All category GeoDataFrames are empty.")

    return pd.concat(tagged, ignore_index=True)


def filter_by_osm_tags(
    gdf: gpd.GeoDataFrame,
    osm_tags: list[dict],
) -> gpd.GeoDataFrame:
    """
    Filter a GeoDataFrame to rows matching any of the given OSM tag rules.

    Args:
        gdf:      GeoDataFrame with OSM tag columns (e.g., 'amenity', 'shop').
        osm_tags: List of tag rules from categories.yaml.
                  Each rule is {"key": "amenity", "values": ["pharmacy"]}.

    Returns:
        Filtered GeoDataFrame — rows that match at least one tag rule.

    TODO: Implement this function.
          For each rule in osm_tags:
            - Check if the key column exists in gdf
            - Filter rows where gdf[key].isin(values)
          Combine all matches with OR logic (pd.concat + drop_duplicates).
    """
    raise NotImplementedError(
        "TODO: implement filter_by_osm_tags.\n"
        "Hint: iterate over osm_tags, filter gdf by each key/values pair,\n"
        "then combine all matching rows."
    )
