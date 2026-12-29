import re


VAGUE_WORDS = [
    "modern",
    "simple",
    "quickly",
    "asap",
    "user-friendly",
    "attractive",
    "best",
    "advanced"
]


def detect_vague_words(text: str) -> list[str]:
    found_words = []

    for word in VAGUE_WORDS:
        pattern = r"\b" + re.escape(word) + r"\b"

        if re.search(pattern, text, re.IGNORECASE):
            found_words.append(word)

    return found_words

def extract_requirements(text: str) -> list[str]:
    requirements = []

    patterns = [
        r"website",
        r"login",
        r"dashboard",
        r"payment",
        r"contact form",
        r"admin panel",
        r"mobile responsive"
    ]

    for pattern in patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)

        for match in matches:
            if match.lower() not in [item.lower() for item in requirements]:
                requirements.append(match)

    return requirements

def classify_requirement(text: str, keyword: str) -> dict:
    match = re.search(re.escape(keyword), text, re.IGNORECASE)

    if not match:
        return {
            "item": keyword,
            "status": "missing",
            "evidence": None,
            "reason": "Not mentioned in the client request."
        }

    evidence = match.group(0)

    return {
        "item": keyword,
        "status": "confirmed",
        "evidence": evidence,
        "reason": "Explicitly mentioned in the request."
    }

def analyze_request(text: str) -> dict:
    extracted = extract_requirements(text)

    requirements = []

    standard_requirements = [
        "website",
        "login",
        "dashboard",
        "payment",
        "contact form",
        "admin panel",
        "mobile responsive"
    ]

    for keyword in standard_requirements:
        result = classify_requirement(text, keyword)
        requirements.append(result)

    vague_words = detect_vague_words(text)

    return {
        "original_request": text,
        "requirements": requirements,
        "detected_features": extracted,
        "vague_words": vague_words
    }