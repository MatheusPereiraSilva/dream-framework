from typing import List, Dict, Any
from dream.backends.base import BaseMemoryBackend

class InMemoryBackend(BaseMemoryBackend):

    def __init__(self):
        self._data = []

    def store(self, content: str, metadata: Dict[str, Any]) -> None:
        self._data.append({
            "content": content,
            "metadata": metadata
        })

    def search(self, query: str, top_k: int) -> List[Dict[str, Any]]:
        results = [
            item for item in self._data
            if query.lower() in item["content"].lower()
        ]
        return results[:top_k]
