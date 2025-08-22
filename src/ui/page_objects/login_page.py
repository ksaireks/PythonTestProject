from attr import attrs

from ui.locators_provider.locators.login import LoginLocators
from ui.page_objects.base_page import BasePage


@attrs
class LoginPage(BasePage):

    def login(self, user):
        self.locator(LoginLocators.email).fill(user.email)
        self.locator(LoginLocators.next_step).click()
        self.locator(LoginLocators.password).fill(user.password)
        self.locator(LoginLocators.next_step).click()
        self.expect(LoginLocators.login_validation).to_be_visible()
        return 1

    def fill_email(self, email):
        if email is None:
            raise ValueError("Email cannot be None")
        self.locator(LoginLocators.email).fill(email)
        return self

    def next_step(self):
        self.locator(LoginLocators.next_step).click()
        return self

    def validate_email_error(self, email=True, exists=False):
        if exists:
            if email:
                self.expect(LoginLocators.wrong_email).to_be_visible()
            else:
                self.expect(LoginLocators.incorrect_email).to_be_visible()
        else:
            self.expect(LoginLocators.wrong_email).not_to_be_visible()
        return self

    def validate_password_error(self, exists=False):
        if exists:
            self.expect(LoginLocators.wrong_password).to_be_visible()
        else:
            self.expect(LoginLocators.wrong_password).not_to_be_visible()
        return self

    def fill_password(self, password):
        if password is None:
            raise ValueError("Email cannot be None")
        self.locator(LoginLocators.password).fill(password)
        return self

    def login_success(self):
        self.expect(LoginLocators.login_validation).to_be_visible()
        return self
