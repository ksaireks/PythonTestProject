from common.enum.locator_selectors import LocatorSelectors
from ui.locators_provider.locators_provider import LocatorsProvider


class MainLocators:
    login = LocatorsProvider(
        web=(LocatorSelectors.XPATH, "//header/div/a[contains(@href, 'accounts.google.com/ServiceLogin')]")
    )
