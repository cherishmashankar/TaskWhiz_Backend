from task_processing.preprocess.normalizer import normalize_text

from task_processing.preprocess.priority_extractor import (
    extract_priority,
    remove_priority_words,
)

from task_processing.preprocess.date_context_extractor import (
    extract_date_context,
)


from task_processing.preprocess.reminder_extractor import (
    extract_reminder,
    merge_reminder_context,
)

from task_processing.preprocess.due_date_extractor import (
    extract_due_date,
)

from task_processing.preprocess.task_item_extractor import (
    extract_task_items,
)

from task_processing.preprocess.tag_extractor import (
    extract_tag,
)

from task_processing.preprocess.cleanup import (
    remove_date_words,
)

def preprocess_task(raw_input: str) -> dict:

    text = normalize_text(raw_input)

    date_context = extract_date_context(text)

    priority = extract_priority(text)

    tag = extract_tag(text)

    text = remove_priority_words(text)

    reminder_text, text = extract_reminder(text)

    reminder_text = merge_reminder_context(
        reminder_text,
        date_context
    )

    due_date_text, text = extract_due_date(text)

    task_items, text_for_ai = extract_task_items(text)

    text_for_ai = remove_date_words(text_for_ai)

    task_items = [
        remove_date_words(item)
        for item in task_items
    ]

    return {
        "rawInput": raw_input,
        "textForAI": text_for_ai,
        "detectedDueDate": due_date_text,
        "detectedReminder": reminder_text,
        "detectedPriority": priority,
        "detectedTaskItems": task_items,
        "detectedTag": tag,
    }


if __name__ == "__main__":

    examples = [
        "I have to plan the project tomorrow, set reminder at 2pm",

        "Finish Android assignment by Friday urgent",

        "Assignment due tomorrow, remind me at 8pm",

        "Buy milk, eggs and bread tomorrow",

        "Prepare for interview: revise Kotlin, practice DSA and mock interview",

        "Pay electricity bill before Monday",

        "Remind me on 21st March at 2pm to submit tax documents",
    ]

    for example in examples:

        print("\nINPUT:", example)

        print(preprocess_task(example))