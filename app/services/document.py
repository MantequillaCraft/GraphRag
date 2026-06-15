from fastapi import UploadFile

from app.models import Document, DocumentCreate


class DocumentService:
    documents: dict[str, Document]

    def __init__(self) -> None:
        self.documents = {}

    async def register_document(self, kb_id, document: UploadFile) -> Document:
        content = await document.read()
        new_document = Document(
            kb_id=kb_id,
            name=str(document.filename),
            source_type=str(document.content_type),
            size_bytes=len(content),
            status="pending",
        )

        self.documents[new_document.id] = new_document
        return new_document

    async def get_document(self, doc_id) -> Document | None:
        return self.documents.get(doc_id)

    async def list_documents_by_kb(self, kb_id) -> dict[str, Document]:
        documents = {}

        for doc in self.documents.values():
            if doc.kb_id == kb_id:
                documents[doc.id] = doc

        return documents


service = DocumentService()
