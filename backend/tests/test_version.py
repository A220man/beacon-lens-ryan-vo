"""Tests for application version utility."""

import pytest
from pathlib import Path

from app.core.version import get_version


def test_get_version_returns_string():
    """get_version() should return a non-empty string."""
    version = get_version()
    assert isinstance(version, str)
    assert len(version) > 0


def test_get_version_consistency():
    """get_version() should return the same value on repeated calls (caching)."""
    v1 = get_version()
    v2 = get_version()
    assert v1 == v2


def test_get_version_matches_version_file():
    """get_version() should match the VERSION file at project root."""
    version = get_version()
    version_file = Path(__file__).resolve().parent.parent.parent / "VERSION"
    assert version == version_file.read_text(encoding="utf-8").strip()


def test_get_version_integration_with_health_endpoint():
    """get_version() should produce the version returned by the health endpoint."""
    from fastapi import FastAPI
    from fastapi.testclient import TestClient

    # This test verifies the version is consistent across the stack
    # by checking the health endpoint returns the same version
    from app.main import app

    client = TestClient(app)
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["version"] == get_version()
    assert data["status"] == "ok"
