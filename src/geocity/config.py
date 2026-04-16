"""
config.py — Load YAML configuration files.

Why YAML?
  Human-readable, easy to edit, supports comments.
  We keep city configs separate from category configs so new cities
  can be added without touching shared settings.

Usage:
  from geocity.config import load_city_config, load_categories

  city = load_city_config("warsaw")
  crs  = city["city"]["crs_projected"]  # -> "EPSG:2180"
"""

import yaml
from pathlib import Path


# Locate the project root: two levels up from src/geocity/config.py
# src/geocity/config.py -> src/geocity -> src -> project_root
PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIGS_DIR = PROJECT_ROOT / "configs"


def load_yaml(filepath: Path) -> dict:
    """Read a YAML file and return its contents as a Python dictionary."""
    with open(filepath, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_project_config() -> dict:
    """Load the global project configuration (configs/project.yaml)."""
    return load_yaml(CONFIGS_DIR / "project.yaml")


def load_categories() -> dict:
    """Load POI category definitions (configs/categories.yaml)."""
    return load_yaml(CONFIGS_DIR / "categories.yaml")


def load_city_config(city_name: str) -> dict:
    """
    Load a city-specific configuration file.

    Args:
        city_name: Lowercase city name matching a YAML file in configs/.
                   Example: 'warsaw' -> loads configs/warsaw.yaml

    Raises:
        FileNotFoundError: If no config file exists for that city name.
    """
    config_file = CONFIGS_DIR / f"{city_name}.yaml"

    if not config_file.exists():
        raise FileNotFoundError(
            f"No config found for city '{city_name}'. "
            f"Expected at: {config_file}\n"
            f"Available configs: {[f.stem for f in CONFIGS_DIR.glob('*.yaml')]}"
        )

    return load_yaml(config_file)


def get_city_crs(city_config: dict) -> str:
    """
    Return the projected CRS for a city (e.g. 'EPSG:2180').

    We use a projected CRS (coordinates in meters, not degrees) for:
      - Buffer calculations (e.g., 1125m walking radius)
      - Distance measurements between points
      - Area calculations

    For storage and display, we use EPSG:4326 (degrees).
    """
    return city_config["city"]["crs_projected"]
