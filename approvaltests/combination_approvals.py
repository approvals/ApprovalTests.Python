from collections.abc import Callable, Iterable, Sequence
from itertools import product
from typing import Any

from approval_utilities.utilities.logger.simple_logger import SimpleLogger
from approvaltests.approvals import initialize_options, verify
from approvaltests.core.options import Options
from approvaltests.core.reporter import Reporter
from approvaltests.pairwise_combinations import get_best_covering_pairs
from approvaltests.reporters.testing_reporter import ReporterForTesting

VariationForEachParameter = Sequence[Sequence[Any]]
CombinationsOfParameters = Sequence[Sequence[Any]]


def calculate_total_size(input_arguments: VariationForEachParameter) -> int:
    from functools import reduce

    return reduce(
        lambda current_size, arguments: len(arguments) * current_size,
        input_arguments,
        1,
    )


def verify_best_covering_pairs(
    function_under_test: Callable[..., Any],
    input_arguments: VariationForEachParameter,
    formatter: Callable[[Sequence[Any], Any], str] | None = None,
    reporter: ReporterForTesting | None = None,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    combinations = get_best_covering_pairs(input_arguments)
    count = len(combinations)

    text = print_combinations(formatter, function_under_test, combinations)
    options = initialize_options(options, reporter)
    total = calculate_total_size(input_arguments)

    header = f"Testing an optimized {count}/{total} scenarios:\n\n"
    verify(header + text, options=options)


def run_all_combinations(
    function_under_test: Callable[..., Any],
    input_arguments: VariationForEachParameter,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    exception_handler: Callable[[BaseException], None] = SimpleLogger.warning,
) -> None:
    parameter_combinations = product(*input_arguments)
    for args in parameter_combinations:
        try:
            function_under_test(*args)
        except BaseException as exception:
            exception_handler(exception)


def _get_label_formatter(labels: list[str]) -> Callable[[Sequence[Any], Any], str]:
    def formatter(inputs: Sequence[Any], output: Any) -> str:
        labeled_inputs = ", ".join(
            [f"{label}: {input}" for label, input in zip(labels, inputs)]
        )
        return f"({labeled_inputs}) => {output}\n"

    return formatter


def verify_all_combinations_with_labeled_input(
    function_under_test: Callable[..., Any],
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
    **kwargs: Any,
) -> None:
    labels = list(kwargs.keys())
    input_arguments = [kwargs[key] for key in kwargs]

    verify_all_combinations(
        function_under_test,
        input_arguments,
        formatter=_get_label_formatter(labels),
        options=options,
    )


def verify_all_combinations(
    function_under_test: Callable[..., Any],
    input_arguments: VariationForEachParameter,
    formatter: Callable[[Sequence[Any], Any], str] | None = None,
    reporter: ReporterForTesting | None = None,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    """Run func with all possible combinations of args and verify outputs against the recorded approval file.

    Args:
        function_under_test (function): function under test.
        input_arguments: list of values to test for each input argument.  For example, a function f(product, quantity)
            could be tested with the input_arguments [['water', 'cola'], [1, 4]], which would result in outputs for the
            following calls being recorded and verified: f('water', 1), f('water', 4), f('cola', 1), f('cola', 4).
        formatter (function): function for formatting the function inputs/outputs before they are recorded to an
            approval file for comparison.
        reporter (approvaltests.reporter.Reporter): an approval reporter.

    Raises:
        ApprovalException: if the results to not match the approved results.
    """
    options = initialize_options(options, reporter)
    verify_all_combinations_with_namer(
        function_under_test, input_arguments, formatter, None, options=options
    )


def verify_all_combinations_with_namer(
    function_under_test: Callable[..., Any],
    input_arguments: VariationForEachParameter,
    formatter: Callable[[Sequence[Any], Any], str] | None = None,
    reporter: Reporter | None = None,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    """Run func with all possible combinations of args and verify outputs against the recorded approval file.

    Args:
        function_under_test (function): function under test.
        input_arguments: list of values to test for each input argument.  For example, a function f(product, quantity)
            could be tested with the input_arguments [['water', 'cola'], [1, 4]], which would result in outputs for the
            following calls being recorded and verified: f('water', 1), f('water', 4), f('cola', 1), f('cola', 4).
        namer (approvaltests.core.Namer): A namer that defines the name of received and approved files.
        formatter (function): function for formatting the function inputs/outputs before they are recorded to an
            approval file for comparison.
        reporter (approvaltests.reporter.Reporter): an approval reporter.

    Raises:
        ApprovalException: if the results to not match the approved results.
    """
    text = print_combinations(formatter, function_under_test, product(*input_arguments))
    options = initialize_options(options, reporter)
    verify(text, options=options)


def print_combinations(
    formatter: Callable[[Sequence[Any], Any], str] | None,
    function_under_test: Callable[..., Any],
    parameter_combinations: Iterable[Sequence[Any]],
) -> str:
    formatter = formatter or args_and_result_formatter
    approval_strings = []
    for args in parameter_combinations:
        try:
            result = function_under_test(*args)
        except BaseException as exception:
            result = exception
        approval_strings.append(formatter(args, result))
    return "".join(approval_strings)


def args_and_result_formatter(args: Sequence[Any], result: Any) -> str:
    return f"args: {args!r} => {result!r}\n"


async def print_combinations_async(
    formatter: Callable[[Sequence[Any], Any], str] | None,
    function_under_test: Callable[..., Any],
    parameter_combinations: Iterable[Sequence[Any]],
) -> str:
    formatter = formatter or args_and_result_formatter
    approval_strings = []
    for args in parameter_combinations:
        try:
            result = await function_under_test(*args)
        except BaseException as exception:
            result = exception
        approval_strings.append(formatter(args, result))
    return "".join(approval_strings)


async def verify_all_combinations_async(
    function_under_test: Callable[..., Any],
    input_arguments: VariationForEachParameter,
    formatter: Callable[[Sequence[Any], Any], str] | None = None,
    reporter: ReporterForTesting | None = None,
    *,
    options: Options | None = None,
) -> None:
    options = initialize_options(options, reporter)
    text = await print_combinations_async(
        formatter, function_under_test, product(*input_arguments)
    )
    verify(text, options=options)


async def verify_all_combinations_with_labeled_input_async(
    function_under_test: Callable[..., Any],
    *,
    options: Options | None = None,
    **kwargs: Any,
) -> None:
    labels = list(kwargs.keys())
    input_arguments = [kwargs[key] for key in kwargs]

    await verify_all_combinations_async(
        function_under_test,
        input_arguments,
        formatter=_get_label_formatter(labels),
        options=options,
    )


def verify_logging_for_all_combinations(
    function_to_run: Callable[..., Any],
    input_arguments: VariationForEachParameter,
    *,  # enforce keyword arguments - https://www.python.org/dev/peps/pep-3102/
    options: Options | None = None,
) -> None:
    def printer(*args: Any) -> None:
        SimpleLogger._wrapper.get().log_line(f"Running inputs {args} => ")
        with SimpleLogger._wrapper.get().indent():
            function_to_run(*args)

    output = SimpleLogger.log_to_string()
    run_all_combinations(printer, input_arguments)
    verify(output, options=options)
