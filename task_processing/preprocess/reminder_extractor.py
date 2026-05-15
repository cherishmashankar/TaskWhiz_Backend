import re
from task_processing.preprocess.normalizer import normalize_text

REMINDER_PATTERNS = [
    "remind me",
    "set reminder",
    "set a reminder",
    "notify me",
    "alert me",
    "ping me",
    "don't let me forget",
    "dont let me forget",
]


def extract_reminder(text: str) -> tuple[str | None, str]:
    lower = text.lower()

    for keyword in REMINDER_PATTERNS:
        pattern = rf"{re.escape(keyword)}(.*)"

        match = re.search(pattern, lower, flags=re.IGNORECASE)

        if match:
            reminder_text = match.group(1).strip()

            cleaned_text = re.sub(
                pattern,
                "",
                text,
                flags=re.IGNORECASE
            )

            return (
                normalize_text(reminder_text),
                normalize_text(cleaned_text)
            )

    return None, text


def merge_reminder_context(
    reminder_text: str | None,
    date_context: str | None
) -> str | None:

    if not reminder_text:
        return None

    if not date_context:
        return reminder_text

    if date_context.lower() in reminder_text.lower():
        return reminder_text

    return f"{date_context} {reminder_text}"