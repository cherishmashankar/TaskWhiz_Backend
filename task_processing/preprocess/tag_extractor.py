TAG_MAPPING = {
    "work": [
        "meeting",
        "project",
        "client",
        "presentation",
        "report",
    ],

    "study": [
        "assignment",
        "exam",
        "study",
        "interview",
        "leetcode",
    ],

    "shopping": [
        "buy",
        "groceries",
        "milk",
        "eggs",
        "bread",
        "order",
    ],

    "health": [
        "doctor",
        "medicine",
        "gym",
        "workout",
    ],

    "finance": [
        "bill",
        "rent",
        "tax",
        "payment",
    ]
}


def extract_tag(text: str) -> str | None:
    lower = text.lower()

    for tag, keywords in TAG_MAPPING.items():

        if any(keyword in lower for keyword in keywords):
            return tag

    return None