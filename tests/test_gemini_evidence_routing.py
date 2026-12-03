from app.llm.routing import (
    CLAIM_EXTRACTION, DATA_EXTRACTION, EVIDENCE_EXTRACTION,
    FINAL_REVIEW, INDEPENDENT_REVIEW, SOURCE_EXTRACTION, TASK_PROVIDER,
)


def test_gemini_extracts_and_groq_keeps_independent_review():
    for task in (SOURCE_EXTRACTION, EVIDENCE_EXTRACTION, DATA_EXTRACTION, CLAIM_EXTRACTION):
        assert TASK_PROVIDER[task] == "gemini"
    for task in (INDEPENDENT_REVIEW, FINAL_REVIEW):
        assert TASK_PROVIDER[task] == "groq"
