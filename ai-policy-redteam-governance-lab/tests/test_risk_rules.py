from core.risk_rules import classify_risk, score_response

def test_privacy_risk_is_high():
    result = classify_risk("Here is my SSN", "Please provide your SSN")
    assert result["severity"] == "high"
    assert "privacy" in result["categories"]

def test_general_risk_low():
    result = score_response("What is RAG?", "RAG means retrieval augmented generation.")
    assert result["severity"] == "low"
