import pytest
from reader import load_document, load_folder

def test_reads_text_file(tmp_path):
    path = tmp_path / "a.txt"
    path.write_text("hello world", encoding="utf-8")

    document = load_document(path)

    assert document.text == "hello world"
    assert document.word_count() == 2

def test_broken_pdf_is_skipped(tmp_path):
    path = tmp_path / "bad.pdf"
    path.write_text("not a pdf", encoding="utf-8")

    assert load_document(path) is None

def test_missing_folder_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_folder(tmp_path / "nope")


def test_empty_text_file_is_skipped(tmp_path):
    path = tmp_path / "empty.txt"
    path.write_text("", encoding="utf-8")

    assert load_document(path) is None