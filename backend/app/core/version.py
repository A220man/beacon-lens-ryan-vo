"""Application version utilities.

This module provides functions to retrieve the application version
from various possible locations with a well-defined priority order.

Priority order:
1. Development: VERSION file 3 levels up from this module (project root)
2. System install / AppImage: /usr/share/beacon-lens/VERSION or /opt/beacon-lens/VERSION
3. Fallback: "1.0.0" — intentionally uncached for re-discovery
"""

#: Fallback version string used when no VERSION file is found.
#: Intentionally uncached so that re-discovery works if a VERSION file
#: is added later (e.g. after AppImage build).
FALLBACK_VERSION = "1.0.0"

#: Number of directory levels to traverse from `backend/app/core/` to reach the project root
DEVELOPMENT_PATH_DEPTH = 3

from pathlib import Path


def get_version() -> str:
    """Get application version from VERSION file.

    Looks for VERSION file from multiple possible locations with a
    priority order: development > system install / AppImage > fallback.
    Does NOT cache the fallback version so that re-discovery works
    if a VERSION file is added later (e.g. after AppImage build).

    Returns:
        Version string from the first found VERSION file, or the
        fallback version if no VERSION file exists at any known location.

    Note:
        The fallback version is NOT cached, allowing re-discovery of
        a VERSION file if one is added to the filesystem after initial
        import (e.g. during AppImage build process).
    """
    # Look for VERSION file from project root
    # In development: project root is 3 levels up from this file
    # In AppImage: VERSION file is bundled at a known location
    current_dir = Path(__file__).resolve().parent

    # Check multiple possible locations
    # Priority order: development > system install / AppImage > fallback
    possible_paths = [
        current_dir / ".." / ".." / ".." / "VERSION",  # development (from backend/app/core/)
        current_dir / ".." / ".." / "app" / "VERSION",  # alternative: VERSION inside app package
        Path("/usr/share/beacon-lens/VERSION"),  # system install + AppImage (usr/share)
        Path("/opt/beacon-lens/VERSION"),  # alternative system install + AppImage (opt)
    ]

    for path in possible_paths:
        try:
            if path.exists():
                return path.read_text(encoding="utf-8").strip()
        except OSError:
            continue

    # Fallback — do NOT cache, so re-check on next call
    return FALLBACK_VERSION
