# Changelog

## 1.16.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.15.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.14.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.13.1 — bugfix

### Fixed
- Version resolution: removed global `_version` cache in `backend/app/core/version.py`
  - The original code cached the fallback version `"1.0.0"` permanently, meaning once the
    fallback was hit (no VERSION file found at any path), all subsequent calls would always
    return `"1.0.0"` even if a VERSION file was later added to the filesystem (e.g. after
    AppImage build or deployment).
  - Fix: Fallback `"1.0.0"` is no longer cached; each call re-checks the possible VERSION
    file paths, enabling re-discovery if a VERSION file is added after initial startup.

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint
### Added
- **version-consistency**: Application version now reads from VERSION file at runtime
  - New `backend/app/core/version.py` utility to load version from VERSION file
  - Health endpoint (`/api/v1/health`) returns dynamic version from VERSION file
  - Root endpoint (`/`) returns dynamic version from VERSION file
  - FastAPI app metadata (`version`) uses VERSION file
  - Updated tests to expect correct version (1.5.0)


Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

### Added
- **linux-packaging**: AppImage build via linuxdeploy with frontend bundling
  - Updated `backend/Dockerfile.appimage` to build React frontend and bundle static assets
  - Updated `backend/app/main.py` to serve frontend static files in AppImage mode via `FRONTEND_STATIC_DIR`
  - GitHub Actions release workflow (`.github/workflows/release.yml`) for AppImage, DEB, and RPM builds
  - AppImage test script (`packaging/test_appimage.sh`) validating structure and dependencies
  - Single binary runs on Linux without installation, includes frontend

### Changed
- Backend entrypoint script in AppImage now exports `FRONTEND_STATIC_DIR` for static file serving
- AppImage includes complete Python environment with all dependencies bundled

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## [1.1.0] — auth-oidc complete

### Added
- OIDC/Keycloak authentication with PKCE (Proof Key for Code Exchange)
- JWT token validation with RS256 via Keycloak JWKS endpoint
- Role-based access control (viewer, operator, admin) with `get_viewer`, `get_operator`, `get_admin` dependencies
- Protected project API endpoints requiring valid Bearer token
- Frontend `AuthProvider` with login/logout/callback handling
- Login page and OIDC callback component
- SPA PKCE flow storing verifier/state in `sessionStorage` (no `localStorage` token persistence)
- Auth integration in API client with automatic Bearer token injection
- Auth integration tests with real RSA-signed JWT tokens crossing the ASGI boundary
- Tests for token propagation into protected API endpoints (create/read projects)
- Tests for role denial (token without roles → 403)
- Tests for invalid/missing/mismatched token rejection (wrong issuer, wrong audience, expired, unknown key ID)

### Changed
- Project API endpoints now require valid Bearer token
- Navigation shows Sign In when unauthenticated, Projects/New Project when authenticated
- Test suite updated with auth dependency overrides

### Fixed
- `requirements.txt`: added `greenlet` dependency required by SQLAlchemy async engine
- `requirements.txt`: removed duplicate `httpx` entry
- `.gitignore`: un-ignored `frontend/package-lock.json` so it is tracked for CI

## [1.0.0] — 2026-10-12

### Added
- Repository initialized with core skeleton
- Backend: FastAPI app with `/health` endpoint
- Frontend: React + TypeScript + Vite app
- Project CRUD with SQLite persistence, pagination, filtering, validation
- ComfyUI local generation adapter with workflow submission and polling
- Fountain screenplay parser into structured scenes
- Storyboard engine: scene → prompt → image → PDF/JSON export
- Docker Compose with backend, frontend, Keycloak, PostgreSQL (for Keycloak)
- pytest and Vitest test suites
- GitHub Actions CI workflow
- MIT License
- README with architecture, API reference, and AI/ML evaluation section
