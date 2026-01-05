from abc import ABC, abstractmethod
from typing import Optional

class LLMBase(ABC):
    @abstractmethod
    def generate_response(self, prompt: str, system_message: Optional[str] = None) -> str:
        """
        Generates a response from the LLM based on user prompt and optional system message.
        """
        pass
