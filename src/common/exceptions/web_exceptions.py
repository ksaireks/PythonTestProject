from attr import attrib, attrs


@attrs
class PlaywrightException(Exception):
    locator = attrib(kw_only=True)
    message = attrib(kw_only=True)

    def __str__(self) -> str:
        if self.locator:
            return f"[Locator: {self.locator}] {self.message}"
        return self.message
