from backend.app.analyzer import (
    detect_vague_words,
    extract_requirements,
    classify_requirement
)


def test_detect_vague_words():
    result = detect_vague_words(
        "Build a modern website quickly"
    )
    assert result == ["modern", "quickly"]


def test_extract_requirements():
    result = extract_requirements(
        "Build a website with login and dashboard"
    )
    assert "website" in result
    assert "login" in result
    assert "dashboard" in result


def test_missing_requirement():
    result = classify_requirement(
        "Build a website",
        "payment"
    )
    assert result["status"] == "missing"


def test_confirmed_requirement():
    result = classify_requirement(
        "Build a website with login",
        "login"
    )
    assert result["status"] == "confirmed"
    assert result["evidence"] == "login"