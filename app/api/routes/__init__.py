from .health import router as HealthRouter
from .knowledge_base import router as KnowledgeBaseRouter
from .document import router as DocumentRouter

__all__ = ["HealthRouter", "KnowledgeBaseRouter", "DocumentRouter"]
