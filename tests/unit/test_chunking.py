from backend.knowledge_service.services.chunking import split_text


def test_split_text_returns_chunks() -> None:
    text = "a" * 1200
    chunks = split_text(text, chunk_size=300, overlap=30)
    assert len(chunks) >= 4
    assert chunks[0] == "a" * 300
