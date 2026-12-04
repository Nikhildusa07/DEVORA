"""Regression guard for the cross-spawn security fix.

GHSA-ghv9-86vm-4v8m is fixed in cross-spawn 7.1.0. The frontend lockfile
resolves cross-spawn transitively, so keep it at or above the fixed version.
"""

import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
FRONTEND_LOCK = REPO_ROOT / "frontend" / "package-lock.json"


def _version_tuple(version):
    return tuple(int(part) for part in version.split(".") if part.isdigit())


def test_cross_spawn_is_at_least_fixed_version():
    lock = json.loads(FRONTEND_LOCK.read_text(encoding="utf-8"))
    cross_spawn = lock["packages"]["node_modules/cross-spawn"]

    assert _version_tuple(cross_spawn["version"]) >= (7, 1, 0), (
        f"cross-spawn is at {cross_spawn['version']!r}, expected at least '7.1.0'"
    )
