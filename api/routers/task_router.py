from typing import Annotated

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import JSONResponse

from schemas import (
    DeleteResult,
    DeleteTaskResponse,
    PaginatedTaskResponse,
    PaginationMeta,
    SingleTaskResponse,
    TaskCreate,
    TaskDeleteBody,
    TaskResponse,
    TaskUpdate,
)
from services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["tasks"])

_service = TaskService()


def _json(model, status_code: int = 200) -> JSONResponse:
    return JSONResponse(content=model.model_dump(by_alias=True, mode="json"), status_code=status_code)


@router.get("/", response_model=PaginatedTaskResponse)
def list_tasks(
    page:  Annotated[int, Query(ge=1)]        = 1,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
):
    total = _service.count_tasks()
    tasks = _service.list_tasks(page=page, limit=limit)
    meta  = PaginationMeta.build(page=page, limit=limit, total=total)
    return _json(PaginatedTaskResponse(
        data=[TaskResponse.model_validate(t) for t in tasks],
        meta=meta,
    ))


@router.get("/{task_id}", response_model=SingleTaskResponse)
def get_task(task_id: int):
    task = _service.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail=f"Tâche {task_id} non trouvée")
    return _json(SingleTaskResponse(data=TaskResponse.model_validate(task)))


@router.post("/", response_model=SingleTaskResponse, status_code=201)
def create_task(body: TaskCreate):
    task = _service.create_task(title=body.title, description=body.description)
    return _json(SingleTaskResponse(data=TaskResponse.model_validate(task)), status_code=201)


@router.put("/{task_id}", response_model=SingleTaskResponse)
def update_task(task_id: int, body: TaskUpdate):
    task = _service.update_task(
        task_id=task_id,
        new_title=body.title,
        new_description=body.description,
    )
    return _json(SingleTaskResponse(data=TaskResponse.model_validate(task)))


@router.delete("/", response_model=DeleteTaskResponse)
def delete_tasks(body: TaskDeleteBody):
    result = _service.delete_tasks(body.ids)
    return _json(DeleteTaskResponse(
        data=DeleteResult(requested=result["requested"], deleted=result["deleted"])
    ))
