from pytest import Config

from .pytest_config import set_pytest_config


def pytest_configure(config: Config) -> None:
    set_pytest_config(config)
