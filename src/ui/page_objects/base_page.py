from attr import Factory, attrib, attrs, validators
from playwright.sync_api import Locator, expect

from common.enum.locator_selectors import LocatorSelectors
from common.exceptions.web_exceptions import PlaywrightException
from ui.driver.driver import Driver
from ui.locators_provider.locators_provider import LocatorsProvider


class LocatorWrapper:
    def __init__(self, locator: Locator):
        self.locator = locator

    def __getattr__(self, name):
        method = getattr(self.locator, name)

        def wrapper(*args, **kwargs):
            try:
                return method(*args, **kwargs)
            except (AssertionError, TimeoutError) as e:
                raise PlaywrightException(locator=str(self.locator), message=f"[{name.upper()}] {e}") from e

        return wrapper


class ExpectWrapper:
    def __init__(self, locator: Locator):
        self.locator = locator
        self._expect = expect(locator)

    def __getattr__(self, name):
        method = getattr(self._expect, name)

        def wrapper(*args, **kwargs):
            try:
                return method(*args, **kwargs)
            except (AssertionError, TimeoutError) as e:
                raise PlaywrightException(locator=str(self.locator), message=f"[EXPECT::{name}] {e}") from e

        return wrapper


@attrs
class BasePage:
    driver: Driver = attrib(validator=validators.instance_of(Driver))
    page = attrib(default=Factory(lambda self: self.driver.page, takes_self=True))

    def locator_reformat(self, locator_provider: LocatorsProvider):
        locator_type, value = getattr(locator_provider, str(self.driver.environment_type))
        match locator_type:
            case LocatorSelectors.XPATH:
                return self.page.locator(f"xpath={value}")
            case LocatorSelectors.CSS:
                return self.page.locator(value)
            case LocatorSelectors.ID:
                return self.page.locator(f"#{value}")
            case _:
                raise ValueError(f"Unsupported selector type: {locator_type}")

    def locator(self, locator_provider: LocatorsProvider) -> LocatorWrapper:
        return LocatorWrapper(locator=self.locator_reformat(locator_provider))

    def expect(self, locator_provider: LocatorsProvider) -> ExpectWrapper:
        return ExpectWrapper(locator=self.locator_reformat(locator_provider))
