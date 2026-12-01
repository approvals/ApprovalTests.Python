class GenericDiffReporterConfig:
    def __init__(self, name: str, path: str, extra_args: list[str] | None = None):
        self.name = name
        self.path = path
        self.extra_args = extra_args or []

    def serialize(self) -> list[str | list[str]]:
        result: list[str | list[str]] = [self.name, self.path]
        if self.extra_args:
            result.append(self.extra_args)
        return result


def create_config(config: list[str] | list[str | list[str]]) -> GenericDiffReporterConfig:
    name, path, *rest = config
    assert isinstance(name, str)
    assert isinstance(path, str)
    extra_args = rest[0] if rest else None
    assert extra_args is None or isinstance(extra_args, list)
    return GenericDiffReporterConfig(name, path, extra_args)
