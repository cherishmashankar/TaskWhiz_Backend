from task_processing.preprocess.preprocessor import preprocess_task
from task_processing.ai.llama_service import LlamaService
from task_processing.ai.title_cleaner import TitleCleaner
from task_processing.postprocess.final_mapper import build_final_task


class TaskPipeline:
    def __init__(
        self,
        model_path: str,
        timezone: str = "Europe/Berlin",
    ):
        self.timezone = timezone

        llama_service = LlamaService(model_path=model_path)
        self.title_cleaner = TitleCleaner(llama_service)

    def process(self, raw_input: str) -> dict:
        preprocessing_result = preprocess_task(raw_input)

        ai_title = self.title_cleaner.clean_title(
            preprocessing_result.get("textForAI", "")
        )

        final_task = build_final_task(
            preprocessing_result=preprocessing_result,
            ai_title=ai_title,
            timezone=self.timezone,
        )

        return final_task


if __name__ == "__main__":
    pipeline = TaskPipeline(
        model_path="model/Llama-3.2-1B-Instruct-Q4_K_M.gguf",
        timezone="Europe/Berlin",
    )

    examples = [
        "I have to plan the project tomorrow, set reminder at 2pm",
        "Finish Android assignment by Friday urgent",
        "Buy milk, eggs and bread tomorrow",
        "Assignment due tomorrow, remind me at 8pm",
    ]

    for example in examples:
        print("\nINPUT:", example)
        print(pipeline.process(example))