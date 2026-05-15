from task_processing.postprocess.final_mapper import build_final_task


examples = [
    {
        "preprocessing": {
            "rawInput": "I have to plan the project tomorrow, set reminder at 2pm",
            "textForAI": "I have to plan the project",
            "detectedDueDate": None,
            "detectedReminder": "tomorrow 2pm",
            "detectedPriority": 2,
            "detectedTaskItems": ["Math", "Science"],
            "detectedTag": "work",
        },
        "aiTitle": "Plan the project",
    },
    {
        "preprocessing": {
            "rawInput": "Finish Android assignment by Friday urgent",
            "textForAI": "Finish Android assignment",
            "detectedDueDate": "Friday",
            "detectedReminder": None,
            "detectedPriority": 3,
            "detectedTaskItems": [],
            "detectedTag": "study",
        },
        "aiTitle": "Finish Android assignment",
    },
    {
        "preprocessing": {
            "rawInput": "Buy milk, eggs and bread tomorrow",
            "textForAI": "Buy groceries",
            "detectedDueDate": None,
            "detectedReminder": None,
            "detectedPriority": 2,
            "detectedTaskItems": [
                "Buy milk",
                "Buy eggs",
                "Buy bread",
            ],
            "detectedTag": "shopping",
        },
        "aiTitle": "Buy groceries",
    },
]


for example in examples:
    result = build_final_task(
        preprocessing_result=example["preprocessing"],
        ai_title=example["aiTitle"],
        timezone="Europe/Berlin"
    )

    print("\nFINAL TASK:")
    print(result)