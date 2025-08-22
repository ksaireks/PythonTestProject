import os
from datetime import datetime
from pathlib import Path

import pytest
from loguru import logger

from common.logger import ConfigurateLogger
from configs.config import Config


def pytest_addoption(parser):
    parser.addoption("--environment_type", action="store", default="web", help="Environment to run tests in")


@pytest.fixture(scope="session", autouse=True)
def project_environment_type(request):
    return request.config.getoption("--environment_type")


@pytest.fixture(autouse=True, scope="session")
def project_config(project_environment_type):
    yield Config(environment_type=project_environment_type)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture(autouse=True, scope="session")
def log(project_config):
    ConfigurateLogger(project_config)


@pytest.fixture(scope="function", autouse=True)
def test_failed_check(request, driver):
    yield
    if request.node.rep_setup.failed:
        logger.info("setting up a test failed!", request.node.nodeid)
    elif request.node.rep_setup.passed:
        if request.node.rep_call.failed:
            nodeid = request.node.funcargs["driver"]
            take_screenshot(nodeid, driver)
            logger.error("Test was failed failed", request.node.name)


def take_screenshot(nodeid, driver):
    file_path = os.path.join(
        Path(__file__).parent.parent,
        "var",
        "report",
        f'{nodeid}_{datetime.today().strftime("%Y-%m-%d_%H:%M")}.png',
    )
    driver.page.screenshot(path=file_path)
    logger.error(f"Screenshot path - {file_path}")
