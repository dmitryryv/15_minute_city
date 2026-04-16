"""
crs.py — Coordinate Reference System (CRS) utilities.

What is a CRS?
  A CRS defines how coordinates (pairs of numbers) map to real locations on Earth.

Two main types:

  1. Geographic CRS (e.g., EPSG:4326 / WGS84)
     - Coordinates are in DEGREES: longitude (X) and latitude (Y)
     - Good for: storing data, GPS, web maps
     - Bad for: measuring distances or areas (1 degree ≠ same distance everywhere)

  2. Projected CRS (e.g., EPSG:2180 for Poland)
     - Coordinates are in METERS on a flattened surface
     - Good for: distance calculations, buffers, area analysis
     - Bad for: global data (flat map = distortion, especially far from center)

The golden rule:
  - STORE data in EPSG:4326 (universal, easy to share)
  - CALCULATE distances in a local projected CRS (accurate meters)
  - DISPLAY in whatever the map requires

Usage:
  from geocity.crs import ensure_projected, to_wgs84

  gdf_meters = ensure_projected(gdf, "EPSG:2180")  # now safe to buffer
  buffer = gdf_meters.buffer(1125)                  # 1125 meters
  gdf_saved = to_wgs84(gdf_meters)                  # back to degrees for saving
"""

import geopandas as gpd


def reproject(gdf: gpd.GeoDataFrame, target_crs: str) -> gpd.GeoDataFrame:
    """
    Reproject a GeoDataFrame to a different CRS.

    Returns a new GeoDataFrame — the input is not modified.

    Args:
        gdf:        Input GeoDataFrame (must already have a CRS assigned).
        target_crs: Target CRS as an EPSG string, e.g. 'EPSG:2180'.
    """
    if gdf.crs is None:
        raise ValueError(
            "GeoDataFrame has no CRS set. "
            "Assign one first: gdf = gdf.set_crs('EPSG:4326')"
        )
    return gdf.to_crs(target_crs)


def ensure_projected(gdf: gpd.GeoDataFrame, projected_crs: str) -> gpd.GeoDataFrame:
    """
    Ensure a GeoDataFrame is in a projected CRS (coordinates in meters).

    Call this before any distance or buffer operation to avoid the common mistake
    of computing buffers in degrees instead of meters.

    If the GeoDataFrame is already in the requested projected CRS, it is returned
    unchanged. If it's in a geographic CRS (degrees), it is reprojected.

    Args:
        gdf:           Input GeoDataFrame.
        projected_crs: Target projected CRS, e.g. 'EPSG:2180'.
    """
    if gdf.crs is None:
        raise ValueError("GeoDataFrame has no CRS assigned.")

    if gdf.crs.is_geographic:
        print(f"Reprojecting from geographic {gdf.crs.to_string()} to {projected_crs}")
        return gdf.to_crs(projected_crs)

    if gdf.crs.to_string() != projected_crs:
        print(f"Reprojecting from {gdf.crs.to_string()} to {projected_crs}")
        return gdf.to_crs(projected_crs)

    return gdf  # Already in the right CRS


def to_wgs84(gdf: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
    """
    Convert a GeoDataFrame to WGS84 (EPSG:4326) — standard GPS/web CRS.

    Use this before saving data for sharing or web display.
    """
    return gdf.to_crs("EPSG:4326")


def check_crs(gdf: gpd.GeoDataFrame, expected_epsg: int) -> bool:
    """
    Check whether a GeoDataFrame is in a given CRS.

    Args:
        gdf:           GeoDataFrame to check.
        expected_epsg: EPSG code as an integer, e.g. 4326 or 2180.

    Returns:
        True if the CRS matches, False otherwise.
    """
    if gdf.crs is None:
        return False
    return gdf.crs.to_epsg() == expected_epsg
