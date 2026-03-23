"""
文件功能概述: 提供多格式文档导入、分块、向量化与入库接口。
输入输出约定: 输入为知识库ID与上传文件；输出为导入状态、文档ID与分块数量。
关键业务逻辑说明: 完成解析→切分→嵌入→向量入库→知识库版本递增的完整导入链路。
"""

from uuid import uuid4

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status

from backend.common.security import require_roles
from backend.knowledge_service.models import DocumentImportResult
from backend.knowledge_service.repos.postgres_repo import kb_repo
from backend.knowledge_service.repos.qdrant_repo import ChunkRecord, vector_repo
from backend.knowledge_service.services.chunking import split_text
from backend.knowledge_service.services.embedding import fake_embedding
from backend.knowledge_service.services.importers import parse_by_ext
from backend.knowledge_service.services.versioning import bump_kb_version

router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("/import", response_model=DocumentImportResult, dependencies=[Depends(require_roles({"admin", "editor"}))])
async def import_document(kb_id: str = Form(...), file: UploadFile = File(...)) -> DocumentImportResult:
    if kb_repo.get(kb_id) is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Knowledge base not found")
    content = await file.read()
    text = parse_by_ext(file.filename or "unknown.txt", content)
    chunks = split_text(text)
    document_id = str(uuid4())
    records = [
        ChunkRecord(
            kb_id=kb_id,
            document_id=document_id,
            chunk_text=chunk,
            vector=fake_embedding(chunk),
            source=file.filename or "unknown",
        )
        for chunk in chunks
    ]
    vector_repo.upsert(records)
    bump_kb_version(kb_id)
    return DocumentImportResult(document_id=document_id, chunk_count=len(records), status="imported")
