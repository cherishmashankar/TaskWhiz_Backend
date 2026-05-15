from task_processing.postprocess.date_converter import (
    parse_due_date,
    parse_reminder_datetime,
)
from task_processing.postprocess.validator import (
    validate_title,
    validate_priority,
    validate_task_items,
)


def build_final_task(
    preprocessing_result: dict,
    ai_title: str | None,
    timezone: str = "Europe/Berlin"
) -> dict:
    title = validate_title(
        ai_title=ai_title,
        fallback_title=preprocessing_result.get("textForAI", "")
    )

    due_at = parse_due_date(
        preprocessing_result.get("detectedDueDate"),
        timezone
    )

    reminder_at = parse_reminder_datetime(
        preprocessing_result.get("detectedReminder"),
        timezone
    )

    priority = validate_priority(
        preprocessing_result.get("detectedPriority")
    )

    task_items = validate_task_items(
        preprocessing_result.get("detectedTaskItems", []),
        title
    )

    return {
        "title": title,
        "dueAt": due_at,
        "reminderAt": reminder_at,
        "priorityLevel": priority,
        "taskItems": task_items,
        "tag": preprocessing_result.get("detectedTag"),
        "rawInput": preprocessing_result.get("rawInput"),
    }