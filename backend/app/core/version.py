"""Application version utilities."""

from pathlib import Path


def get_version() -> str:
    """Get application version from VERSION file.

    Looks for VERSION file from multiple possible locations with a
    priority order: development > system install / AppImage > fallback.
    Does NOT cache the fallback version so that re-discovery works
    if a VERSION file is added later (e.g. after AppImage build).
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
    return "1.0.0"


def get_app_info() -> dict[str, str]:
    """Get application info dict for health endpoint."""
    from app.core.config import get_settings

    settings = get_settings()
    return {
        "name": settings.app_name,
        "version": get_version(),
        "environment": settings.app_env,
    }
