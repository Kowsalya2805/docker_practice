
from pathlib import Path

def test_html_file_exists():
    assert Path("index.html").exists()

def test_html_contains_title():
    content = Path("index.html").read_text()
    assert "My First Docker App" in content

def test_html_contains_hello_docker():
    content = Path("index.html").read_text()
    assert "Hello Docker!" in content
