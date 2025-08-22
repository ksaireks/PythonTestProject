import pytest

from models.users.user_model import UserModel
from ui.page_objects.login_page import LoginPage
from ui.page_objects.main_page import MainPage


@pytest.fixture(scope="class")
def main_page(driver):
    yield MainPage(driver=driver)


@pytest.fixture(scope="class")
def login_page(driver):
    yield LoginPage(driver=driver)


@pytest.fixture(scope="class")
def correct_user():
    yield UserModel()
