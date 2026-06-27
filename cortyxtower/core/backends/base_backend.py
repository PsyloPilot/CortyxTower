import abc

class BaseBackend(abc.ABC):
    """
    Base class for all CortyxTower backends.
    Every backend must implement this interface.
    """

    # Unique backend name (e.g., "openrouter", "ollama", "lmstudio")
    name: str = "base"

    # Optional: human-readable label
    label: str = "Base Backend"

    # Whether this backend is available (API key present, server reachable, etc.)
    available: bool = False

    # Optional: capability flags
    supports_chat: bool = True
    supports_embeddings: bool = False
    supports_tools: bool = False

    def __init__(self):
        """
        Backends should set:
        - self.available
        - any required configuration
        """
        pass

    @abc.abstractmethod
    def generate(self, prompt: str, **kwargs) -> str:
        """
        Generate a text response from the backend.
        Must be implemented by all subclasses.

        Returns:
            str: The generated text.
        """
        raise NotImplementedError

    def health(self) -> dict:
        """
        Optional health check.
        Backends may override this to provide diagnostics.
        """
        return {
            "name": self.name,
            "available": self.available,
            "supports_chat": self.supports_chat,
            "supports_embeddings": self.supports_embeddings,
            "supports_tools": self.supports_tools,
        }
