from attr import attrib, attrs


def locator_format_validator(instance, attribute, value):
    if value is not None and not isinstance(value, tuple):
        raise ValueError(f"Error locator format value - {value}. Expected like (By.ID, locator_id)")
    return value


@attrs
class LocatorsProvider:
    web = attrib(kw_only=True, default=None, validator=locator_format_validator, on_setattr=locator_format_validator)
