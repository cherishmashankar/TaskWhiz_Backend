import re
from task_processing.preprocess.normalizer import normalize_text

HIGH_PRIORITY_WORDS = [
    "urgent",
    "urgently",
    "asap",
    "important",
    "high priority",
    "critical",
    "immediately",
    "right away",
]

LOW_PRIORITY_WORDS = [
    "low priority",
    "no rush",
    "whenever",
    "later",
    "eventually",
]


def extract_priority(text: str) -> int:
    lower = text.lower()

    if any(word in lower for word in HIGH_PRIORITY_WORDS):
        return 3

    if any(word in lower for word in LOW_PRIORITY_WORDS):
        return 1

    return 2


def remove_priority_words(text: str) -> str:
    cleaned = text

    for word in HIGH_PRIORITY_WORDS + LOW_PRIORITY_WORDS:
        cleaned = re.sub(
            rf"\b{re.escape(word)}\b",
            "",
            cleaned,
            flags=re.IGNORECASE
        )

    return normalize_text(cleaned)