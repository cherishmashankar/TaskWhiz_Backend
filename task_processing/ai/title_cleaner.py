from task_processing.ai.prompt_builder import (
    build_title_cleanup_prompt,
)

from task_processing.ai.llama_service import (
    LlamaService,
)


class TitleCleaner:

    def __init__(self, llama_service: LlamaService):
        self.llama_service = llama_service

    def clean_title(self, text_for_ai: str) -> str:

        if not text_for_ai or not text_for_ai.strip():
            return ""

        prompt = build_title_cleanup_prompt(
            text_for_ai=text_for_ai
        )

        response = self.llama_service.generate(
            prompt=prompt,
            max_tokens=32,
        )

        cleaned_title = (
            response
            .strip()
            .replace('"', '')
            .replace("\n", "")
        )

        return cleaned_title