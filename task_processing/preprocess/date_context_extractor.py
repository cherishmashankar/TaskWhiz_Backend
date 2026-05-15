import re


DATE_WORDS = [
    "today",
    "tomorrow",
    "tonight",
    "morning",
    "afternoon",
    "evening",
    "monday",
    "tuesday",
    "wednesday",
    "thursday",
    "friday",
    "saturday",
    "sunday",
    "next week",
    "next month",
]

ABSOLUTE_DATE_PATTERNS = [
    r"\b\d{1,2}(st|nd|rd|th)?\s+(jan|feb|march|april|may|june|july|aug|sep|oct|nov|dec)[a-z]*\b",

    r"\b(jan|feb|march|april|may|june|july|aug|sep|oct|nov|dec)[a-z]*\s+\d{1,2}\b",

    r"\b\d{1,2}/\d{1,2}/\d{2,4}\b",

    r"\b\d{4}-\d{2}-\d{2}\b"
]

TIME_PATTERN = r"\b\d{1,2}(:\d{2})?\s?(am|pm)?\b"


def extract_date_context(text: str) -> str | None:
    lower = text.lower()

    for word in DATE_WORDS:
        if re.search(rf"\b{re.escape(word)}\b", lower):
            return word

    for pattern in ABSOLUTE_DATE_PATTERNS:
        match = re.search(pattern, lower, flags=re.IGNORECASE)

        if match:
            return match.group()

    return None


def extract_time_context(text: str) -> str | None:
    match = re.search(TIME_PATTERN, text, flags=re.IGNORECASE)

    if match:
        return match.group()

    return None