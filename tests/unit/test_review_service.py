from backend.review_service.api.review import review
from backend.review_service.models import ReviewRequest, ReviewResponse


def _messages(response: ReviewResponse) -> list[str]:
    return [issue.message for issue in response.issues]


def test_review_does_not_duplicate_enhancement_issues() -> None:
    response = review(ReviewRequest(kb_id="kb-review-dedupe", content="短内容", rule_profile="general"))
    messages = _messages(response)
    assert messages.count("内容信息密度较低") == 1
    assert messages.count("逻辑连接词不足") == 1


def test_review_uses_profile_min_length() -> None:
    content = "字" * 159 + "。"
    general = review(ReviewRequest(kb_id="kb-review-general", content=content, rule_profile="general"))
    academic = review(ReviewRequest(kb_id="kb-review-academic", content=content, rule_profile="academic"))
    assert "内容信息密度较低" not in _messages(general)
    assert "内容信息密度较低" in _messages(academic)


def test_review_has_unique_issues() -> None:
    response = review(ReviewRequest(kb_id="kb-review-unique", content="短内容", rule_profile="general"))
    keys = [(issue.layer, issue.message, issue.offset) for issue in response.issues]
    assert len(keys) == len(set(keys))
