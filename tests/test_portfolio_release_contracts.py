import os
import re
from pathlib import Path
import pytest

REPO_ROOT = Path(r"C:\Users\bily\Documents\Codex\2026-11-29\actualizare-obligatorie-f-r-ollama-i\work\release-history")
PORTFOLIO_DIR = REPO_ROOT / "site" / "portfolio"
ASSETS_DIR = PORTFOLIO_DIR / "assets"
WORKFLOW_FILE = REPO_ROOT / ".github" / "workflows" / "static.yml"


def test_portfolio_favicons_exist():
    assert (ASSETS_DIR / "favicon.ico").is_file(), "favicon.ico missing from assets"
    assert (ASSETS_DIR / "favicon.svg").is_file(), "favicon.svg missing from assets"
    assert (PORTFOLIO_DIR / "favicon.ico").is_file(), "favicon.ico missing from portfolio root"


def test_multi_agent_architecture_asset_exists():
    assert (ASSETS_DIR / "multi-agent-architecture.svg").is_file(), "multi-agent-architecture.svg missing"


def test_all_html_pages_link_favicon():
    pages = ["index.html", "core.html", "cv.html", "live.html", "start-here.html", "wow.html"]
    for page in pages:
        p = PORTFOLIO_DIR / page
        assert p.is_file(), f"{page} not found"
        text = p.read_text(encoding="utf-8")
        assert 'rel="icon"' in text, f"{page} missing favicon link"


def test_static_workflow_deploys_all_assets_and_verifies():
    assert WORKFLOW_FILE.is_file(), "static.yml workflow not found"
    text = WORKFLOW_FILE.read_text(encoding="utf-8")
    assert "multi-agent-architecture.svg" in text
    assert "favicon.ico" in text
    assert "test -s _site/assets/multi-agent-architecture.svg" in text
    assert "test -s _site/assets/favicon.ico" in text


def test_index_metrics_disambiguation():
    index_text = (PORTFOLIO_DIR / "index.html").read_text(encoding="utf-8")
    assert "37" in index_text and "genesis baseline" in index_text.lower()
    assert "51" in index_text and "Public Portfolio Tests" in index_text
    assert "112" in index_text and "Public Core Tests" in index_text
    assert "433" in index_text and "Two-Agent Repair Milestone" in index_text
    assert "576" in index_text and "PC1313 Private Lab Suite" in index_text
    assert "Codex (CLI / Codebase Refactoring)" in index_text
