from enum import Enum

from typing_extensions import override


class SplitCode:
    def __init__(self, before_method: str, after_method: str, tab: str) -> None:
        self.before_method = before_method
        self.after_method = after_method
        self.tab = tab

    @override
    def __str__(self) -> str:
        return f"before:\n{self.before_method}\nafter:\n{self.after_method}\ntab: '{self.tab}'\n"

    @staticmethod
    def on_method(code: str, method_name: str) -> "SplitCode":
        lines = code.split("\n")
        before = []
        after = []
        tab = "    "

        class State(Enum):
            BEFORE = 0
            IN_SIGNATURE = 1
            FIRST_LINE_OF_METHOD_BODY = 2
            IN_DOCSTRING = 3
            AFTER_DOCTSTRING = 4

        state = State.BEFORE
        found_method = False
        open_brackets = 0
        doc_string_quotes = '"""'
        method_starts = (f"def {method_name}(", f"async def {method_name}(")

        for line in lines:
            stripped_line = line.strip()
            if not found_method and stripped_line.startswith(method_starts):
                found_method = True
                state = State.IN_SIGNATURE
                open_brackets = 0
            if state == State.IN_SIGNATURE:
                before.append(line)
                open_brackets += sum(line.count(c) for c in "([{")
                open_brackets -= sum(line.count(c) for c in ")]}")
                if open_brackets <= 0 and stripped_line.endswith(":"):
                    state = State.FIRST_LINE_OF_METHOD_BODY
            elif state == State.BEFORE:
                before.append(line)
            elif state == State.FIRST_LINE_OF_METHOD_BODY:
                tab = line[: len(line) - len(line.lstrip())]
                doc_string_quotes = stripped_line[:3]
                if doc_string_quotes in ('"""', "'''"):
                    is_one_line_docstring = len(
                        stripped_line
                    ) >= 6 and stripped_line.endswith(doc_string_quotes)
                    state = (
                        State.AFTER_DOCTSTRING
                        if is_one_line_docstring
                        else State.IN_DOCSTRING
                    )
                else:
                    state = State.AFTER_DOCTSTRING
                    after.append(line)
            elif state == State.IN_DOCSTRING:
                if doc_string_quotes in stripped_line:
                    state = State.AFTER_DOCTSTRING
            elif state == State.AFTER_DOCTSTRING:
                after.append(line)
        return SplitCode("\n".join(before), "\n".join(after), tab)

    def indent(self, received_text: str) -> str:
        lines = received_text.split("\n")
        indented_lines = [f"{self.tab}{line}" for line in lines]
        return "\n".join(indented_lines)
