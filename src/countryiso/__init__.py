"""Country ISO code library with Chinese names and full CRUD support."""

from .db import countries, Country

__version__ = "0.1.0"
__all__ = ["countries", "Country"]