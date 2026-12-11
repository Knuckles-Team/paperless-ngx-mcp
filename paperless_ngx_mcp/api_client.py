#!/usr/bin/python
"""Facade re-export of the modular api/ sub-package (backward compatibility)."""

from .api import ApiClientBase, ApiClientDocuments, ApiClientSystem

__all__ = ["ApiClientBase", "ApiClientDocuments", "ApiClientSystem"]
