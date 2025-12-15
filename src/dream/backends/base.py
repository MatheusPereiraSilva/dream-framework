from abc import ABC, abstractmethod
from typing import List, Dict, Any

class BaseMemoryBackend(ABC):

    @abstractmethod
    def store(self, content: str, metadata: Dict[str, Any]) -> None:
        pass

    @abstractmethod
    def search(self, query: str, top_k: int) -> List[Dict[str, Any]]:
        pass
