from datetime import datetime
from fastapi import APIRouter, UploadFile, File, Query
from fastapi.responses import JSONResponse

from app.services import (
    DocumentService,
    KnowledgeBaseService,
    DocumentParserService,
    # EpisodeBuilderService,
    GraphitiService,
    ChunkService,
)

router = APIRouter(prefix="/document", tags=["Document"])


@router.get("/")
async def get_documents_by_kb_id(kb_id: str = Query()):
    response = []
    documents = await DocumentService.list_documents_by_kb(kb_id=kb_id)

    knowledge_base = KnowledgeBaseService.get_knowledge_base(kb_id=kb_id)

    if knowledge_base is None:
        return JSONResponse(
            status_code=404,
            content={"detail": f"There is no Knowledge Base with {kb_id} as id"},
        )

    for doc in documents.values():
        response.append(doc.model_dump())

    return JSONResponse(content=response)


@router.post("/")
async def upload_document(kb_id: str, document: UploadFile = File()):
    knowledge_base = KnowledgeBaseService.get_knowledge_base(kb_id=kb_id)

    if knowledge_base is None:
        return JSONResponse(
            status_code=404,
            content={"detail": f"There is no Knowledge Base with {kb_id} as id"},
        )
    parse_content = await DocumentParserService.parse_upload_file(file=document)
    chunks = ChunkService.chunk_text(parse_content)
    doc = await DocumentService.register_document(kb_id, document)
    # episodes = await EpisodeBuilderService.build_episode(
    #     kb_id=knowledge_base.id,
    #     document_id=response.id,
    #     filename=response.name,
    #     content_type=response.source_type,
    #     chunks=chunks,
    # )

    graphiti_upload_response = await GraphitiService.add_espisode(
        kb_id=kb_id,
        document_id=doc.id,
        filename=doc.name,
        content_type=doc.source_type,
        chunks=chunks,
    )
    content = {
        "status": "success",
        "data": doc.model_dump(),
        "docuemnt_lenght": len(parse_content),
        "total_chunks": len(chunks),
        "neo4j_status": "uploaded" if graphiti_upload_response else "error",
    }
    return JSONResponse(content=content)


@router.get("/{doc_id}")
async def get_document(doc_id: str):
    document = await DocumentService.get_document(doc_id=doc_id)

    if document is None:
        return JSONResponse(
            status_code=404,
            content={"detail": f"There is no Document with {doc_id} as id"},
        )

    return JSONResponse(content=document.model_dump())
