import pytest

from backend.knowledge_service.repos.qdrant_repo import ChunkRecord, vector_repo
from backend.knowledge_service.services.embedding import cosine_similarity, fake_embedding
from backend.knowledge_service.services.retrieval import semantic_search


def test_cosine_similarity_is_scale_invariant() -> None:
    assert cosine_similarity([1.0, 0.0], [5.0, 0.0]) == pytest.approx(1.0)


def test_cosine_similarity_is_zero_for_orthogonal_vectors() -> None:
    assert cosine_similarity([1.0, 0.0], [0.0, 1.0]) == pytest.approx(0.0)


def test_cosine_similarity_is_negative_for_opposite_vectors() -> None:
    assert cosine_similarity([1.0, 0.0], [-1.0, 0.0]) == pytest.approx(-1.0)


def test_cosine_similarity_handles_zero_vector() -> None:
    assert cosine_similarity([0.0, 0.0], [1.0, 0.0]) == 0.0


def test_cosine_similarity_rejects_dimension_mismatch() -> None:
    with pytest.raises(ValueError):
        cosine_similarity([1.0, 2.0], [1.0, 2.0, 3.0])


def _seed(kb_id: str, texts: list[str]) -> None:
    vector_repo.upsert(
        [
            ChunkRecord(
                kb_id=kb_id,
                document_id="doc-1",
                chunk_text=text,
                vector=fake_embedding(text),
                source="test.txt",
            )
            for text in texts
        ]
    )


def test_semantic_search_returns_empty_for_non_positive_top_k() -> None:
    kb_id = "kb-non-positive-top-k"
    _seed(kb_id, ["alpha", "beta"])
    assert semantic_search(kb_id, "alpha", 0) == []
    assert semantic_search(kb_id, "alpha", -3) == []


def test_semantic_search_scores_are_cosine_bounded_and_sorted() -> None:
    kb_id = "kb-cosine-bounded"
    _seed(kb_id, ["alpha beta", "gamma delta"])
    hits = semantic_search(kb_id, "alpha beta", 2)
    scores = [float(hit["score"]) for hit in hits]
    assert scores == sorted(scores, reverse=True)
    assert all(-1.0 <= score <= 1.0 for score in scores)
