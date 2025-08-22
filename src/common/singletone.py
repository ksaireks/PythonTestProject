from collections.abc import Callable
from functools import wraps
from typing import TypeVar

T = TypeVar("T")


def singleton(*cls: type[T] | T, seal_init=True) -> Callable[[type[T]], T] | T:
    def singleton_wrapper(cls: type[T]) -> T:
        cls.__singleton_instance__ = None
        cls.__singleton_new__ = cls.__new__
        cls.__singleton_init__ = cls.__init__
        cls.__singleton_sealed__ = None

        @wraps(cls.__singleton_new__)
        def __new__(cls, *args, **kwargs):
            instance = cls.__singleton_instance__
            if instance is None or (type(instance) is not cls):

                def instantiate():
                    if cls.__singleton_new__ is object.__new__:
                        return object.__new__(cls)
                    else:
                        return cls.__singleton_new__(cls, *args, **kwargs)

                instance = instantiate()
                cls.__singleton_sealed__ = False
                cls.__singleton_instance__ = instance
            return instance

        cls.__new__ = __new__

        @wraps(cls.__singleton_init__)
        def __init__(self, *args, **kwargs):
            if seal_init:
                if not cls.__singleton_sealed__:
                    self.__singleton_init__(*args, **kwargs)
                    cls.__singleton_sealed__ = True
            else:
                self.__singleton_init__(*args, **kwargs)

        cls.__init__ = __init__

        return cls

    return singleton_wrapper if len(cls) == 0 else singleton_wrapper(*cls)
