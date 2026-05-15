import re
from task_processing.preprocess.normalizer import normalize_text
from task_processing.preprocess.date_context_extractor import DATE_WORDS


def remove_date_words(text: str) -> str:
    cleaned = text

    for word in DATE_WORDS:
        cleaned = re.sub(
            rf"\b{re.escape(word)}\b",
            "",
            cleaned,
            flags=re.IGNORECASE
        )

    return normalize_text(cleaned)