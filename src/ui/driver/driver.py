from loguru import logger
from playwright.sync_api import Page, sync_playwright

from common.enum.environment_type import EnvironmentType
from common.singletone import singleton
from configs.config import Config as ProjectConfig


@singleton
class Driver:
    _page: Page = None
    _environment_type: EnvironmentType = None
    _project_configs: ProjectConfig = None
    _playwright = None
    _browser = None

    @classmethod
    def start_from_configs(cls, project_configs: ProjectConfig) -> "Driver":
        cls._project_configs = project_configs
        cls._environment_type = project_configs.environment_type

        logger.info("Starting Playwright browser for UI tests...")

        cls._playwright = sync_playwright().start()
        cls._browser = cls._playwright.chromium.launch(
            headless=project_configs.web.headless,
            args=[
                "--lang=en-US",
                "--no-sandbox",
                "--disable-gpu",
                "--disable-dev-shm-usage",
                "--disable-infobars",
                "--disable-extensions",
                "--disable-browser-side-navigation",
                "--disable-blink-features=AutomationControlled",
            ],
        )

        # install lib like fake-user-agents etc, Faker supports chrome < 63 version
        cls._page = cls._browser.new_page(
            viewport={"width": 1920, "height": 1080},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        )
        cls._page.context.clear_cookies()
        cls._page.goto(project_configs.web.base_url)

        logger.info("Browser started and navigated to base_url")
        return cls()

    @property
    def environment_type(self) -> EnvironmentType:
        return self._environment_type

    @property
    def page(self) -> Page:
        return self._page

    def close(self):
        if self._browser:
            self._browser.close()
        if self._playwright:
            self._playwright.stop()

    def go_to_main_page(self):
        self.page.goto(self._project_configs.web.base_url)
