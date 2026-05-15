from task_processing.ai.llama_service import LlamaService
from task_processing.ai.title_cleaner import TitleCleaner


MODEL_PATH = "model/Llama-3.2-1B-Instruct-Q4_K_M.gguf"

llama_service = LlamaService(MODEL_PATH)
title_cleaner = TitleCleaner(llama_service)

examples = [
    # Simple tasks
    "I have to plan the project",
    "I need to finish Android assignment",
    "please buy groceries",
    "Pay electricity bill",

    # Reminder related
    "Remind me tomorrow at 6pm to call mom",
    "Set reminder Friday 8am for dentist appointment",
    "Don't let me forget the team meeting",
    "Notify me tonight to water the plants",

    # Due date related
    "Finish report by Friday",
    "Assignment due tomorrow",
    "Submit tax documents before Monday",
    "Complete portfolio by next week",

    # # Priority related
    # "Urgently fix the app crash",
    # "ASAP send email to recruiter",
    # "Low priority clean the garage",
    # "No rush organize desk setup",

    # # Shopping
    # "Buy milk, eggs and bread",
    # "Order protein powder tomorrow",
    # "Purchase monitor and keyboard",
    # "Get groceries for weekend",

    # # Study / interview
    # "Prepare for Android interview",
    # "Practice DSA problems tonight",
    # "Revise Jetpack Compose concepts",
    # "Study coroutines and Flow",




    # # Work related
    # "Prepare presentation for client meeting",
    # "Review pull requests",
    # "Deploy backend to AWS",
    # "Fix API authentication issue",

    # # Messy natural language
    # "I should probably start working on my resume",
    # "Need to somehow finish taxes this weekend",
    # "Maybe clean the room later",
    # "I really need to prepare for the interview",

    # # Multi-action inputs
    # "Buy groceries and call the bank",
    # "Finish assignment and remind me at 8pm",
    # "Book hotel and reserve flight tickets",
    # "Plan trip and renew passport",

    # Time/date combinations
    "Remind me on 21st March at 2pm to submit documents",
    "Meeting next Friday evening",
    "Doctor appointment tomorrow morning",
    "Pay rent before 5th",

    # Personal tasks
    "Plan birthday party",
    "Call grandmother tonight",
    "Book gym session",
    "Renew driving license",

    # Tech/project tasks
    "Work on TaskWhiz backend architecture",
    "Integrate FastAPI with Android app",
    "Test llama model locally",
    "Optimize preprocessing pipeline",
]

for example in examples:
    print("\nINPUT:", example)
    print("TITLE:", title_cleaner.clean_title(example))