from llama_cpp import Llama


class LlamaService:
    def __init__(self, model_path: str):
        self.llm = Llama(
            model_path=model_path,
            n_ctx=2048,
            n_threads=4,
            verbose=False,
        )

    def generate(self, prompt: str, max_tokens: int = 32) -> str:
        result = self.llm(
            prompt,
            max_tokens=max_tokens,
            temperature=0.0,
            top_p=0.9,
            stop=["\n"]
        )

        return result["choices"][0]["text"].strip()