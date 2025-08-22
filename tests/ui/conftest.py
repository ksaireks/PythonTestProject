import time

import pytest

from common.enum.environment_type import EnvironmentType
from configs.config import Config
from ui.driver.driver import Driver


@pytest.fixture(scope="session", autouse=True)
def driver(project_config: Config):
    project_driver: Driver = Driver.start_from_configs(project_config)
    yield project_driver
    Driver.quit()


@pytest.fixture(scope="function")
def refresh_page(driver):
    if driver.environment_type == EnvironmentType.WEB:
        driver.page.reload()
        time.sleep(0.5)
