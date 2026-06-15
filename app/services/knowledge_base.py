from app.models import KnowledgeBase


class KnowledgeBaseService:
    knowledge_bases: dict[str, KnowledgeBase]

    def __init__(self) -> None:
        self.knowledge_bases = {}

    def create_knowledge_base(self, r_name: str, r_description: str) -> KnowledgeBase:
        new_kb = KnowledgeBase(name=r_name, description=r_description, updated_at=None)
        self.knowledge_bases[new_kb.id] = new_kb
        return new_kb

    def list_knowledge_bases(self) -> dict[str, KnowledgeBase]:
        return self.knowledge_bases

    def get_knowledge_base(self, kb_id) -> KnowledgeBase | None:
        kb = self.knowledge_bases.get(kb_id, None)

        return kb


service = KnowledgeBaseService()
