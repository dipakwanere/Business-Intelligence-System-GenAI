import pytest

# from pathlib import Path
import pandas as pd
from intelli_ai.ingestion.file_loader import load_file


# Create temporary test files for each type
@pytest.fixture
def tmp_files(tmp_path):
    files = {}

    # Text file
    text_file = tmp_path / "test.txt"
    text_file.write_text("Hello World!")
    files["txt"] = text_file

    # CSV file
    csv_file = tmp_path / "test.csv"
    csv_file.write_text("col1,col2\n1,2\n3,4")
    files["csv"] = csv_file

    # Excel file
    excel_file = tmp_path / "test.xlsx"
    # import openpyxl
    import pandas as pd

    df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
    df.to_excel(excel_file, index=False)
    files["xlsx"] = excel_file

    # Markdown file
    md_file = tmp_path / "test.md"
    md_file.write_text("# Header\nSome text")
    files["md"] = md_file

    # Binary file (simulate image/audio)
    bin_file = tmp_path / "test.bin"
    bin_file.write_bytes(b"\x00\x01\x02")
    files["bin"] = bin_file

    yield files


def test_load_text_file(tmp_files):
    content = load_file(tmp_files["txt"])
    assert isinstance(content, str)
    assert "Hello" in content


def test_load_csv_file(tmp_files):
    df = load_file(tmp_files["csv"])
    assert isinstance(df, pd.DataFrame)
    assert df.shape == (2, 2)


def test_load_excel_file(tmp_files):
    df = load_file(tmp_files["xlsx"])
    assert isinstance(df, pd.DataFrame)
    assert df.shape == (2, 2)


def test_load_md_file(tmp_files):
    content = load_file(tmp_files["md"])
    assert isinstance(content, str)
    assert "Header" in content


def test_load_binary_file(tmp_files):
    content = load_file(tmp_files["bin"])
    assert isinstance(content, bytes)
    assert len(content) == 3
