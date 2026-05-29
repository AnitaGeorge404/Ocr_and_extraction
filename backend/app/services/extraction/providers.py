from abc import ABC, abstractmethod


class LLMProvider(ABC):
    @abstractmethod
    async def extract(self, prompt: str) -> dict:
        raise NotImplementedError


class OpenAIProvider(LLMProvider):
    async def extract(self, prompt: str) -> dict:
        return {"provider": "openai", "prompt_used": prompt}


class GeminiProvider(LLMProvider):
    async def extract(self, prompt: str) -> dict:
        return {"provider": "gemini", "prompt_used": prompt}


class GroqProvider(LLMProvider):
    async def extract(self, prompt: str) -> dict:
        return {"provider": "groq", "prompt_used": prompt}

