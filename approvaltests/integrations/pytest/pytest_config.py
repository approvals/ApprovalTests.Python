from pytest import Config


class PytestConfig:
    test_naming_patterns = ["test_*"]

    @staticmethod
    def set_config(config: Config) -> None:
        PytestConfig.test_naming_patterns = config.getini("python_functions")


def set_pytest_config(config: Config) -> None:
    PytestConfig.set_config(config)
