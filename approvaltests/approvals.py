import argparse
import xml.dom.minidom
from collections.abc import Callable, Iterable, Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Union

import approvaltests.namer.default_namer_factory
import approvaltests.reporters.default_reporter_factory
from approval_utilities import utils
from approval_utilities.approvaltests.core.executable_command import ExecutableCommand
from approval_utilities.approvaltests.core.verifiable import Verifiable
from approval_utilities.list_utils import format_list
from approval_utilities.utilities.exceptions.exception_utils import to_string
from approval_utilities.utilities.map_reduce import first
from approvaltests.approval_exception import ApprovalException
from approvaltests.binary_writer import BinaryWriter
from approvaltests.core import Reporter, Writer
from approvaltests.core.format_wrapper import AlwaysMatch, FormatWrapper
from approvaltests.core.namer import Namer
from approvaltests.core.options import Options
from approvaltests.existing_file_writer import ExistingFileWriter
from approvaltests.file_approver import FileApprover
from approvaltests.namer.stack_frame_namer import StackFrameNamer
from approvaltests.reporters.diff_reporter import DiffReporter
from approvaltests.reporters.executable_command_reporter import (
    ExecutableCommandReporter,
)
from approvaltests.string_writer import StringWriter
from approvaltests.verifiable_objects.formatter_of_argparse_namespace import (
    FormatterWrapperOfArgparseNamespace,
)

__unittest = True
__tracebackhide__ = True

# typing.ByteString was removed in Python 3.14
_ByteString = Union[bytes, bytearray, memoryview]


class Settings:
    def allow_multiple_verify_calls_for_this_method(self) -> None:
        class_and_method = get_default_namer().get_file_name()

        def allow_method(filename: str) -> bool:
            return class_and_method in filename

        # make it so we do not raise an eerror if someonee calls it twice
        FileApprover.add_allowed_duplicates(allow_method)


def settings() -> Settings:
    return Settings()


def set_default_reporter(reporter: Reporter) -> None:
    return approvaltests.reporters.default_reporter_factory.set_default_reporter(
        reporter
    )


def get_default_reporter() -> Reporter:
    return approvaltests.reporters.default_reporter_factory.get_default_reporter()


def get_reporter(reporter: Reporter | None) -> Reporter:
    return approvaltests.reporters.default_reporter_factory.get_reporter(reporter)


def get_default_namer(additional_information: str = "") -> StackFrameNamer:
    from approvaltests.namer.default_name import get_default_namer as get_namer

    return get_namer(additional_information)


def verify(
    data: Any,
    reporter: Reporter | None = None,
    namer: Namer | None = None,
    encoding: str | None = None,
    errors: str | None = None,
    newline: str | None = None,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    """Verify data against a previously approved version.

    Args:
        data: The object to verify. It is converted to text and compared with the
            approved file from a previous run.

        reporter: An optional Reporter. If None, the default reporter is used;
            see get_default_reporter().

        namer: An optional Namer. If None, the namer from options is used.

        encoding, errors, newline: Control how the received text is written to disk.
            They have the same meaning as in the built-in open().

    Raises:
        ApprovalException: If the received text does not match the approved text.
    """
    data = find_formatter_for_specified_class(data)

    options = initialize_options(options, reporter)

    if isinstance(data, Verifiable):
        parameters = data.get_verify_parameters(options)
        options = parameters.options

    namer_to_use = namer or options.namer
    verify_with_namer(
        data,
        namer_to_use,
        encoding=encoding,
        errors=errors,
        newline=newline,
        options=options,
    )


format_wrappers = [FormatterWrapperOfArgparseNamespace(), AlwaysMatch()]


@contextmanager
def register_formatter(formatter: FormatWrapper) -> Iterator[None]:
    format_wrappers.insert(0, formatter)
    try:
        yield
    finally:
        format_wrappers.remove(formatter)


def find_formatter_for_specified_class(data: Any) -> Any:
    wrapper = first(format_wrappers, lambda f: f.is_match(data))
    return wrapper.wrap(data)


def verify_binary(
    data: _ByteString,
    file_extension_with_dot: str,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    options = initialize_options(options, None).for_file.with_extension(
        file_extension_with_dot
    )
    verify_with_namer_and_writer(
        options.namer,
        BinaryWriter(data, file_extension_with_dot),
        None,
        options=options,
    )


def initialize_options(
    options: Options | None, reporter: Reporter | None = None
) -> Options:
    if options is None:
        options = Options()
    if reporter is not None:
        options = options.with_reporter(reporter)
    return options


def verify_with_namer(
    data: Any,
    namer: Namer,
    reporter: Reporter | None = None,
    encoding: str | None = None,
    errors: str | None = None,
    newline: str | None = None,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    """Verify data against a previously approved version, using the given namer.

    Args:
        data: The object to verify. It is converted to text with str() and compared
            with the approved file from a previous run.

        namer: A Namer instance used for naming approved and received data files.

        reporter: An optional Reporter. If None, the default reporter is used;
            see get_default_reporter().

        encoding, errors, newline: Control how the received text is written to disk.
            They have the same meaning as in the built-in open().

    Raises:
        ApprovalException: If the received text does not match the approved text.
    """
    options = initialize_options(options, reporter)
    writer = StringWriter(
        options.scrub(str(data)),
        extension=options.for_file.file_extention,
        encoding=encoding,
        errors=errors,
        newline=newline,
    )
    verify_with_namer_and_writer(namer, writer, options=options)


def verify_with_namer_and_writer(
    namer: Namer,
    writer: Writer,
    reporter: Reporter | None = None,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    options = initialize_options(options, reporter)
    error = FileApprover.verify(namer, writer, options.reporter, options.comparator)
    if error:
        raise ApprovalException(error)


# begin-snippet: verify_as_json
def verify_as_json(
    object_to_verify: Any,
    reporter: Reporter | None = None,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    deserialize_json_fields: bool = False,
    options: Options | None = None,
) -> None:
    if deserialize_json_fields:
        object_to_verify = utils.deserialize_json_fields(object_to_verify)
    options = initialize_options(options, reporter)
    json_text = utils.to_json(object_to_verify) + "\n"
    verify(
        json_text,
        None,
        encoding="utf-8",
        newline="\n",
        options=options.for_file.with_extension(".json"),
    )


# end-snippet


def verify_xml(
    xml_string: str,
    reporter: Reporter | None = None,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    options = initialize_options(options, reporter)
    try:
        dom = xml.dom.minidom.parseString(xml_string)
        pretty_xml = dom.toprettyxml()
    except Exception:
        pretty_xml = xml_string

    verify(pretty_xml, options=options.for_file.with_extension(".xml"))


def verify_html(
    html_string: str,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    options = initialize_options(options)
    try:
        from bs4 import BeautifulSoup

        pretty_html = BeautifulSoup(html_string, "html.parser").prettify()
    except Exception:
        pretty_html = html_string

    verify(pretty_html, options=options.for_file.with_extension(".html"))


def verify_file(
    file_name: str,
    reporter: Reporter | None = None,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    """Verify the contents of a text file against previously approved contents.

    Args:
        file_name: The path to a file. The file will be opened in text mode.

        reporter: An optional Reporter. If None, the default reporter is used;
            see get_default_reporter().

    Raises:
        ApprovalException: If the received text does not match the approved text.
    """
    options = initialize_options(options, reporter)
    options = options.for_file.with_extension(Path(file_name).suffix, no_override=True)
    verify_with_namer_and_writer(
        options.namer, ExistingFileWriter(file_name, options), None, options=options
    )


def verify_all(
    header: str,
    alist: Iterable[Any],
    formatter: Callable[[Any], str] | None = None,
    reporter: DiffReporter | None = None,
    encoding: None = None,
    errors: None = None,
    newline: None = None,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    """Verify a collection of items against a previously approved collection.

    Args:
        header: A header line string to be included before the list of items.

        alist: An iterable series of objects, a string representation of each of which will be
            included in an aggregated string for comparison.

        formatter: An optional callable that returns the string representation of a
            single item from alist.

        reporter: An optional Reporter. If None, the default reporter is used;
            see get_default_reporter().

        encoding, errors, newline: Control how the received text is written to disk.
            They have the same meaning as in the built-in open().

    Raises:
        ApprovalException: If the received text does not match the approved text.
    """
    options = initialize_options(options, reporter)
    text = format_list(alist, formatter, header)
    verify(
        text, None, encoding=encoding, errors=errors, newline=newline, options=options
    )


def verify_exception(
    code_that_throws_exception: Callable[[], Any],
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    result = ""
    try:
        code_that_throws_exception()
        result = "No exception was thrown"
    except BaseException as exception:
        result = to_string(exception)
    verify(result, options=options)


def get_scenario_namer(*scenario_name: Any) -> StackFrameNamer:
    options = approvaltests.namer.default_namer_factory.NamerFactory.with_parameters(
        *scenario_name
    )
    return get_default_namer(
        additional_information=options.for_file.additional_information
    )


def delete_approved_file() -> None:
    filename = Path(get_default_namer().get_approved_file(".txt"))
    if filename.exists():
        filename.unlink()


def verify_executable_command(
    command: ExecutableCommand,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    options = initialize_options(options)
    verify(
        command.get_command(),
        options=options.with_reporter(
            ExecutableCommandReporter(command, options.reporter)
        ),
    )


def verify_argument_parser(
    parser: argparse.ArgumentParser,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    parser.formatter_class = lambda prog: argparse.HelpFormatter(prog, width=200)
    options = options or Options()

    def scrubber(t: str) -> str:
        return t.replace("options:", "<optional header>:").replace(
            "optional arguments:", "<optional header>:"
        )

    verify(
        parser.format_help(),
        options=options.add_scrubber(scrubber),
    )
