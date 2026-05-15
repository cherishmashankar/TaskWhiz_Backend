def validate_title(ai_title: str | None, fallback_title: str) -> str:
    if ai_title and ai_title.strip():
        return ai_title.strip()

    return fallback_title.strip()


def validate_priority(priority: int | None) -> int:
    if priority in [1, 2, 3]:
        return priority

    return 2


def validate_task_items(items: list[str], title: str) -> list[str]:
    cleaned = []
    seen = set()

    for item in items:
        normalized = item.strip()

        if not normalized:
            continue

        if normalized.lower() == title.lower():
            continue

        if normalized.lower() in seen:
            continue

        seen.add(normalized.lower())
        cleaned.append(normalized)

    return cleaned