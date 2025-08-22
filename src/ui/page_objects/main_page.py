from attr import attrs

from ui.locators_provider.locators.login import LoginLocators
from ui.locators_provider.locators.main import MainLocators
from ui.page_objects.base_page import BasePage


@attrs
class MainPage(BasePage):

    def go_to_main_page(self):
        self.page.go_to_main_page()
        return self

    def open_login_page(self):
        self.locator(MainLocators.login).click()
        self.expect(LoginLocators.logo).to_be_visible()
        self.expect(LoginLocators.guest_mode).to_be_visible()
        return 1
