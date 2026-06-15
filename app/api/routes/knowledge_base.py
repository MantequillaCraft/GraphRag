from fastapi.routing import APIRouter
from fastapi.responses import JSONResponse

from app.models import KnoweledgeBaseCreate
from app.services import KnowledgeBaseService

router = APIRouter(prefix="/knowledge-base", tags=["/KnowledgeBase"])


@router.get("/")
async def get_knowledge_bases():
    response = []
    kbs = KnowledgeBaseService.list_knowledge_bases()
    for kb in kbs.values():
        response.append(kb.model_dump())

    return JSONResponse(content=response)


@router.post("/")
async def create_knowledge_base(req: KnoweledgeBaseCreate):
    new_kb = KnowledgeBaseService.create_knowledge_base(
        r_name=req.name,
        r_description=req.description,
    )
    response = {"status": "success", "data": new_kb.model_dump()}

    return JSONResponse(content=response)


@router.get("/{kb_id}")
async def get_knowledge_base(kb_id: str):
    knowledge_base = KnowledgeBaseService.get_knowledge_base(kb_id=kb_id)

    if knowledge_base is None:
        return JSONResponse(
            status_code=404,
            content={"detail": f"There is no Knowledge Base with {kb_id} as id"},
        )

    return JSONResponse(content=knowledge_base.model_dump())
