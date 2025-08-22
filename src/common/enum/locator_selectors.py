from common.enum.base_enum import EnumMetaclass


class LocatorSelectors(metaclass=EnumMetaclass):
    XPATH = "xpath="
    CSS = "css="
    ID = "id="
