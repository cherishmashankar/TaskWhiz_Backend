import re
from task_processing.preprocess.normalizer import normalize_text


DUE_PATTERNS = [
    r"\bdue\s+(.*)",
    r"\bdeadline\s+(.*)",
    r"\bby\s+(.*)",
    r"\bbefore\s+(.*)",
    r"\bcomplete by\s+(.*)",
    r"\bfinish by\s+(.*)",
    r"\bsubmit by\s+(.*)",
]


def extract_due_date(text: str) -> tuple[str | None, str]:

    for pattern in DUE_PATTERNS:
        match = re.search(pattern, text, flags=re.IGNORECASE)

        if match:
            due_text = match.group(1).strip()

            cleaned = re.sub(
                pattern,
                "",
                text,
                flags=re.IGNORECASE
            )

            return (
                normalize_text(due_text),
                normalize_text(cleaned)
            )

    return None, text