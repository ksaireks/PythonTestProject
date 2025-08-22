import logging
import os
import random
import string
from pathlib import Path

import yaml


class BaseConfig:
    def __init__(
        self,
        config_data: str | None = None,
        config_path: str | None = None,
        environment_type: str | None = None,
    ):
        self.environment_type = environment_type or "web"
        if config_data:
            self.config_data = config_data
        else:
            config_path = config_path or os.path.join(Path(__file__).parent.parent, "configs", "config.yml")
            with open(config_path) as data_file:
                self.config_data = yaml.full_load(data_file)


class WebConfig:
    def __init__(self, config_data):
        self.base_url = config_data.get("host")
        self.headless = config_data.get("headless")
        self.language = config_data.get("language")
        self.browser_log_path = config_data.get(
            "browser_log_path",
            os.path.join(
                Path(__file__).parent.parent,
                "var",
                "logs",
                f"browser_log_{''.join(random.choices(string.digits, k=6))}.log",
            ),
        )


class Logger:
    def __init__(self, config_data: dict):
        self.level = config_data.get("level", logging.INFO)
        self.format = config_data.get("format", "<green>{time}</green> {level} | {message}")
        self.colorize = config_data.get("colorize", True)
        self.remove_stderr = config_data.get("remove_stderr", False)
        self.log_path = config_data.get(
            "path",
            os.path.join(
                Path(__file__).parent.parent,
                "var",
                "logs",
                f"run_tests_log_{''.join(random.choices(string.digits, k=6))}.log",
            ),
        )


class Config(BaseConfig):
    def __init__(self, config_data: str | None = None, config_path: str | None = None, environment_type=None):
        super().__init__(config_data, config_path, environment_type)
        self.web = WebConfig(self.config_data["Project"]["environments"]["web"])
        self.log = Logger(self.config_data["Project"]["general"]["log"])
