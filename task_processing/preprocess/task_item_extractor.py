import re
from task_processing.preprocess.normalizer import normalize_text


def extract_task_items(text: str) -> tuple[list[str], str]:

    lower = text.lower()

    if ":" in text:
        title, items = text.split(":", 1)

        split_items = re.split(
            r",|\band\b",
            items,
            flags=re.IGNORECASE
        )

        task_items = [
            normalize_text(item.capitalize())
            for item in split_items
            if item.strip()
        ]

        return task_items, normalize_text(title)

    shopping_verbs = ["buy", "get", "purchase", "order"]

    if any(lower.startswith(v + " ") for v in shopping_verbs):

        if "," in text or " and " in lower:

            first_word = text.split()[0]

            remaining = text[len(first_word):]

            split_items = re.split(
                r",|\band\b",
                remaining,
                flags=re.IGNORECASE
            )

            task_items = [
                normalize_text(f"{first_word.capitalize()} {item}")
                for item in split_items
                if item.strip()
            ]

            return task_items, "Buy groceries"

    return [], text