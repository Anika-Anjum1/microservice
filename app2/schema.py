from pydantic import BaseModel
from typing import Optional
class paybase(BaseModel):

    user_id:Optional[int]=None
    amount:Optional[int]=None
    status:Optional[str]=None
