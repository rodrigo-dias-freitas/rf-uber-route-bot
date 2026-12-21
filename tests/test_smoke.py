from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_project_structure_exists():
    assert (ROOT / "requirements.txt").is_file()
    assert (ROOT / "app" / "bot.py").is_file()

def test_readme_documents_daily_goal():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "R$ 550.00" in readme