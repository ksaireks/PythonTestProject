from attr import Factory, attrib, attrs

from models.base_model import BaseModel
from models.session_model import SessionModel


@attrs
class UserModel(BaseModel):
    email = attrib(default=Factory(lambda self: self.string_utils.get_random_email(), takes_self=True))
    name = attrib(default=Factory(lambda self: self.string_utils.get_random_first_name(), takes_self=True))
    last_name = attrib(default=Factory(lambda self: self.string_utils.get_random_last_name(), takes_self=True))
    session = attrib(default=SessionModel())

    @property
    def username(self):
        return f"{self.name} {self.last_name}"
