from attr import attrib, attrs

from models.base_model import BaseModel


@attrs
class SessionModel(BaseModel):
    headers = attrib(default=None)
