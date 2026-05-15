def build_title_cleanup_prompt(text_for_ai: str) -> str:
    return f"""
You are a task title cleanup engine. Your job is to convert messy user text into a short, punchy, action-oriented task title.

Strict Rules:
1. Output ONLY the final title. No explanation, no quotes, no JSON.
2. Remove meta-reminder phrases (e.g., "Remind me to", "Don't let me forget").
3. Remove non-essential deadlines and time expressions (e.g., "by Friday", "before Monday", "by next week") to keep the title ultra-short.
4. Keep the title strictly under 5 words. Make it natural and action-focused.
5. Maintain the specific topic (e.g., keep "Assignment", do not change it to "Task").

Examples:
Input: Remind me tomorrow at 6pm to call mom
Title: Call mom

Input: Set reminder Friday 8am for dentist appointment
Title: Dentist appointment

Input: Don't let me forget the team meeting
Title: Team meeting

Input: Notify me tonight to water the plants
Title: Water the plants

Input: Finish report by Friday
Title: Finish report

Input: Assignment due tomorrow
Title: Assignment due

Input: Submit tax documents before Monday
Title: Submit tax documents

Input: Complete portfolio by next week
Title: Complete portfolio

Input: {text_for_ai}
Title:
""".strip()