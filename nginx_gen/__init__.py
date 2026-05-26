"""Nginx configuration generator from declarative specs with SSL, reverse proxy, load balancing, and rate limiting"""

from .core import NginxGen

__all__ = ["NginxGen"]
__version__ = "1.0.0"
