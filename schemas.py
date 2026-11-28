from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, StringConstraints


class NoteCreate(BaseModel):
    title: Annotated[
        str,
        StringConstraints(
            strip_whitespace=True,
            min_length=1,
            max_length=255,
        ),
    ]
    content: str | None = None


class NoteOut(BaseModel):
    id: int
    title: str
    content: str | None
    created_at: datetime
