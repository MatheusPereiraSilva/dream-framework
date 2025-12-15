from typing import List, Dict, Any
from dream.backends.base import BaseMemoryBackend
from dream.backends.inmemory import InMemoryBackend

class Memory:
    """
    Core DREAM Memory interface.
    """

    def __init__(self, backend: BaseMemoryBackend | None = None):
        self.backend = backend or InMemoryBackend()

    def ingest(self, content: str, metadata: Dict[str, Any] | None = None) -> None:
        """
        Store a new memory episode.
        """
        self.backend.store(content, metadata or {})

    def retrieve(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """
        Retrieve relevant memory episodes.
        """
        return self.backend.search(query, top_k)