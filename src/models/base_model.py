from attr import Factory, attrib, attrs

from common.string_utils import StringUtils


@attrs
class BaseModel:
    string_utils = attrib(default=Factory(lambda: StringUtils()))
