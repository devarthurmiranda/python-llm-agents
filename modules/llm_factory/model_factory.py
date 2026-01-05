from .gemini import GeminiModel
from .base import LLMBase
from typing import Dict, Type

class ModelFactory:
    _models: Dict[str, Type[LLMBase]] = {
        "gemini-2.0-flash": GeminiModel,
        "gemini-1.5-flash": GeminiModel, # Keeping as fallback
        "gemini-2.0-pro": GeminiModel,
        "gemini-flash-latest": GeminiModel,
    }

    @staticmethod
    def get_model(model_name: str) -> LLMBase:
        if model_name.startswith("gemini"):
            return GeminiModel(model_name=model_name)
        
        # Add other providers here (OpenAI, Local, etc.)
        
        raise ValueError(f"Model {model_name} not supported")

    @classmethod
    def list_available_models(cls):
        return list(cls._models.keys())
