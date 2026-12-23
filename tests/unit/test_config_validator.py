from backend.common.config_validator import _mask_payload


def test_mask_payload_hides_all_provider_api_keys() -> None:
    payload = {
        "openai_api_key": "sk-openai-1234567890",
        "deepseek_api_key": "sk-deepseek-1234567890",
        "glm_api_key": "glm-1234567890abcdef",
        "kimi_api_key": "kimi-1234567890abcdef",
        "claude_api_key": "claude-1234567890abcdef",
    }
    masked = _mask_payload(payload)
    for key, value in payload.items():
        assert masked[key] != value
        assert value not in str(masked[key])
    assert masked["openai_api_key"] == "sk***90"


def test_mask_payload_uses_suffix_rules_for_secret_fields() -> None:
    masked = _mask_payload({"some_vendor_api_key": "abcdef1234567890", "jwt_secret": "jwt-secret-value"})
    assert masked["some_vendor_api_key"] == "ab***90"
    assert masked["jwt_secret"] == "jw***ue"


def test_mask_payload_keeps_regular_values() -> None:
    payload = {"app_name": "rag-for-writing", "gateway_port": 8000}
    assert _mask_payload(payload) == payload
