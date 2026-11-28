from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Annotated

import asyncpg
from fastapi import Depends, FastAPI, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials

from auth import security, verify_token
from database import create_db_pool, init_db
from schemas import NoteCreate, NoteOut


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    pool = await create_db_pool()

    try:
        await init_db(pool)
        app.state.db_pool = pool
        yield
    finally:
        await pool.close()


app = FastAPI(lifespan=lifespan)


@app.post("/notes", status_code=201, response_model=NoteOut)
async def create_note(
    note: NoteCreate,
    request: Request,
    credentials: Annotated[
        HTTPAuthorizationCredentials | None,
        Depends(security),
    ],
) -> NoteOut:
    verify_token(credentials)

    pool: asyncpg.Pool = request.app.state.db_pool

    row = await pool.fetchrow(
        """
        INSERT INTO notes (title, content)
        VALUES ($1, $2)
        RETURNING id, title, content, created_at;
        """,
        note.title,
        note.content,
    )

    if row is None:
        raise RuntimeError("Не удалось создать заметку")

    return NoteOut(
        id=row["id"],
        title=row["title"],
        content=row["content"],
        created_at=row["created_at"],
    )


@app.get("/notes", response_model=list[NoteOut])
async def get_notes(
    request: Request,
    credentials: Annotated[
        HTTPAuthorizationCredentials | None,
        Depends(security),
    ],
) -> list[NoteOut]:
    verify_token(credentials)

    pool: asyncpg.Pool = request.app.state.db_pool

    rows = await pool.fetch(
        """
        SELECT id, title, content, created_at
        FROM notes
        ORDER BY id ASC;
        """
    )

    return [NoteOut(**dict(row)) for row in rows]


@app.delete("/notes/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_note(
    note_id: int,
    request: Request,
    credentials: Annotated[
        HTTPAuthorizationCredentials | None,
        Depends(security),
    ],
) -> None:
    verify_token(credentials)

    pool: asyncpg.Pool = request.app.state.db_pool

    deleted_id = await pool.fetchval(
        """
        DELETE FROM notes
        WHERE id = $1
        RETURNING id;
        """,
        note_id,
    )

    if deleted_id is None:
        raise HTTPException(
            status_code=404,
            detail="Заметка не найдена",
        )
