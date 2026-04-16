"""
io.py — Read and write geospatial data files.

Why GeoPackage (.gpkg)?
  We prefer GeoPackage over Shapefile for output because:
  - Single file (Shapefile needs .shp + .dbf + .shx + .prj + more)
  - No 10-character column name limit (Shapefile limitation)
  - Supports multiple named layers in one file
  - Open standard, works well with QGIS and Python

Why GeoPandas?
  GeoPandas extends pandas DataFrames to handle a geometry column,
  so you can work with spatial data the same way you'd work with a table.
  Each row is a feature (e.g., one pharmacy), with a geometry (a point)
  and any number of attribute columns (name, address, etc.).

Usage:
  from geocity.io import read_geodata, write_geodata

  gdf = read_geodata("data/raw/warsaw/boundary.gpkg")
  write_geodata(gdf, "data/processed/warsaw/boundary_clean.gpkg", layer="boundary")
"""

import geopandas as gpd
from pathlib import Path


def read_geodata(filepath: str | Path) -> gpd.GeoDataFrame:
    """
    Read a geospatial file into a GeoDataFrame.

    Supports: .gpkg, .geojson, .shp, and other formats GeoPandas handles.
    The CRS is read automatically from the file metadata.
    """
    filepath = Path(filepath)

    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    return gpd.read_file(filepath)


def write_geodata(
    gdf: gpd.GeoDataFrame,
    filepath: str | Path,
    layer: str | None = None,
) -> None:
    """
    Write a GeoDataFrame to a geospatial file.

    Args:
        gdf:      GeoDataFrame to save.
        filepath: Output path. Use .gpkg for GeoPackage (recommended).
        layer:    Layer name inside a GeoPackage file (optional but recommended).
                  Ignored for other formats like .geojson or .shp.
    """
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)  # Create directories if needed

    kwargs = {}
    if filepath.suffix == ".gpkg" and layer:
        kwargs["layer"] = layer

    gdf.to_file(filepath, **kwargs)
    print(f"Saved {len(gdf)} features -> {filepath}" + (f" (layer: {layer})" if layer else ""))


def read_gpkg_layer(filepath: str | Path, layer: str) -> gpd.GeoDataFrame:
    """Read a specific named layer from a GeoPackage file."""
    return gpd.read_file(str(filepath), layer=layer)


def list_gpkg_layers(filepath: str | Path) -> list[str]:
    """
    List all layer names stored in a GeoPackage file.

    Useful for inspecting .gpkg files that contain multiple layers
    (e.g., boundary + POIs in one file).
    """
    import fiona
    return fiona.listlayers(str(filepath))
