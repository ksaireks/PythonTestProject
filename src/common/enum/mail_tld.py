from common.enum.base_enum import EnumMetaclass


class MailTld(metaclass=EnumMetaclass):
    COM = "com"
    NET = "net"
    ORG = "org"
    __all__ = [COM, NET, ORG]
