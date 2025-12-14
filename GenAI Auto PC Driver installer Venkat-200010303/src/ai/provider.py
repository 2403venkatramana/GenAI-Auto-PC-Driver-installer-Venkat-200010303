
from abc import ABC, abstractmethod
from typing import Any, Dict, List

class GenAIProvider(ABC):
    @abstractmethod
    def chat(self, message: str, context: Dict[str, Any]) -> str:
        ...

    @abstractmethod
    def suggest_actions(self, message: str, devices: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        ...
