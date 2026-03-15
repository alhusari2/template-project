from pydantic import BaseModel
from typing import Optional

class SimulateItem(BaseModel):
    text: str

class PaginationInput(BaseModel):
    page: Optional[int] = 1
    limit: Optional[int] = 10