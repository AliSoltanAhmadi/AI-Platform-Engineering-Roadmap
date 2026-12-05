import json
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def test_python_and_npm_distributions_share_name_and_version() -> None:
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    npm = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))

    assert pyproject["project"]["name"] == npm["name"] == "ai-platform-learning"
    assert pyproject["project"]["version"] == npm["version"] == "0.1.0"


def test_python_distribution_exposes_learn_and_direct_uvx_commands() -> None:
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))

    assert pyproject["project"]["scripts"] == {
        "learn": "session:main",
        "ai-platform-learning": "session:main",
    }
    data_files = pyproject["tool"]["setuptools"]["data-files"]
    assert "share/ai-platform-learning/content" in data_files
    assert "share/ai-platform-learning/contracts" in data_files


def test_npm_distribution_exposes_public_npx_command() -> None:
    npm = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))

    assert npm["private"] is False
    assert npm["publishConfig"]["access"] == "public"
    assert npm["bin"] == {"ai-platform-learning": "npm/bin/learn.js"}
    assert (ROOT / npm["bin"]["ai-platform-learning"]).is_file()
