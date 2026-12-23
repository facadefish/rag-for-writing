import pytest

from backend.knowledge_service.services.chunking import split_text


def test_split_text_returns_chunks() -> None:
    text = "a" * 1200
    chunks = split_text(text, chunk_size=300, overlap=30)
    assert len(chunks) >= 4
    assert chunks[0] == "a" * 300


def test_split_text_uses_overlap_between_consecutive_chunks() -> None:
    assert split_text("0123456789", chunk_size=4, overlap=2) == ["0123", "2345", "4567", "6789"]


def test_split_text_terminates_when_overlap_is_chunk_size_minus_one() -> None:
    chunks = split_text("abcdefghij", chunk_size=4, overlap=3)
    assert chunks[0] == "abcd"
    assert chunks[-1].endswith("j")
    assert all(chunks)


def test_split_text_rejects_overlap_not_smaller_than_chunk_size() -> None:
    with pytest.raises(ValueError):
        split_text("a" * 50, chunk_size=10, overlap=10)
    with pytest.raises(ValueError):
        split_text("a" * 50, chunk_size=10, overlap=20)


def test_split_text_rejects_non_positive_chunk_size() -> None:
    with pytest.raises(ValueError):
        split_text("a" * 50, chunk_size=0)
    with pytest.raises(ValueError):
        split_text("a" * 50, chunk_size=-3)


def test_split_text_rejects_negative_overlap() -> None:
    with pytest.raises(ValueError):
        split_text("a" * 50, chunk_size=10, overlap=-1)
