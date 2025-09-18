from pydantic import BaseModel
from typing import Optional
class Userbase(BaseModel):

    name:Optional[str]=None
    email:Optional[str]=None
