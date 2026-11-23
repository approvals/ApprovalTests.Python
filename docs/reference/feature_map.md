# Feature Map

A high-level map of what ApprovalTests.Python can do, from the user's point of view.
(`approval_utilities` is not covered here yet.)

To compare with another language, add a column for it.

## Generic

Features that exist in several ApprovalTests ports.

| Area | Feature | Python |
| --- | --- | --- |
| Verify | Verify text or objects | `verify()` |
| Verify | Verify JSON | `verify_as_json()` |
| Verify | Verify XML | `verify_xml()` |
| Verify | Verify HTML | `verify_html()` |
| Verify | Verify binary data | `verify_binary()` ([docs](../how_to/verify-binary.md)) |
| Verify | Verify an existing file | `verify_file()` |
| Verify | Verify exceptions | `verify_exception()` |
| Verify | Verify a list of items | `verify_all()` ([docs](../how_to/test_a_variety_of_values.md)) |
| Verify | Markdown tables | `MarkdownTable` ([docs](markdown_table.md)) |
| Verify | Storyboards | `Storyboard` ([docs](storyboard.md)) |
| Verify | Run a command and approve it | `verify_executable_command()` |
| Verify | Custom verify methods | ✅ ([docs](../how_to/create_custom_verify_methods.md)) |
| Combinations | All combinations | `verify_all_combinations()` ([docs](../how_to/test_combinations_of_inputs.md)) |
| Combinations | Labeled combinations | `verify_all_combinations_with_labeled_input()` |
| Combinations | Pairwise combinations | `verify_best_covering_pairs()` |
| Logs | Simple logger | `SimpleLogger` ([docs](simple_logger.md)) |
| Logs | Log method parameters | ✅ ([docs](../how_to/log_method_parameter_values.md)) |
| Logs | Verify logs and results together | ✅ ([docs](../how_to/verify_both_logs_and_results.md)) |
| Scrubbers | Date scrubbing | `DateScrubber` ([docs](../how_to/scrub_dates.md)) |
| Scrubbers | GUID scrubbing | `scrub_all_guids()` |
| Scrubbers | Regex scrubbing | `create_regex_scrubber()` |
| Scrubbers | Line scrubbing | `create_line_scrubber()` |
| Scrubbers | Combine scrubbers | `combine_scrubbers()` |
| Options | Fluent options object | `Options` ([docs](options.md)) |
| Options | Set file extension | `Options().for_file.with_extension()` |
| Options | Custom comparator | `Options().with_comparator()` |
| Options | Add extra information to file name | `Options().for_file.add_additional_information()` |
| Inline | Approved result inside the test | `Options().inline()` ([docs](../how_to/inline_approvals_with_parse_input.md)) |
| Inline | Automatic / semi-automatic modes | `InlineOptions` |
| Inline | Parse input | `Parse` |
| Naming | Automatic names from test | ✅ ([docs](../explanation/namer_architecture.md)) |
| Naming | Several approvals in one test | `NamerFactory.with_parameters()` ([docs](../how_to/multiple_approvals_per_test.md)) |
| Naming | Templated custom namer | `TemplatedCustomNamer` ([docs](../how_to/use_a_templated_custom_namer.md)) |
| Naming | Approved files folder | `approvaltests_config.json` ([docs](../configuration.md)) |
| Reporters | Diff tool reporters | ✅ ([docs](../how_to/select_a_reporter.md)) |
| Reporters | Default reporter | ✅ ([docs](how_the_default_reporter_works.md)) |
| Reporters | Front-loaded reporters | ✅ ([docs](../how_to/use_front_loaded_reporters.md)) |
| Reporters | Reporter from environment variable | `APPROVAL_TESTS_USE_REPORTER` ([docs](../how_to/use_environment_variable_reporter.md)) |
| Reporters | IntelliJ reporter | ✅ ([docs](../how_to/use_the_intellij_reporter.md)) |
| Reporters | AI coding agent reporter | ✅ |
| Reporters | Clipboard reporters | ✅ |
| Reporters | Auto-approve reporter | `ReporterThatAutomaticallyApproves` |
| Reporters | Quiet reporter | `ReportQuietly` |
| Reporters | Multiple reporters | `MultiReporter` |
| Reporters | Custom reporters | ✅ ([docs](../how_to/create_a_custom_reporter.md)) |
| Workflow | Approve all failing tests | `approve_all` script |
| Workflow | Find abandoned approved files | `remove_abandoned_files` script |
| Workflow | Assert against a file | `assert_against_file()` |

## Python

Features that only make sense in Python.

| Area | Feature | Python |
| --- | --- | --- |
| Test frameworks | pytest | ✅ |
| Test frameworks | unittest | ✅ |
| Verify | Verify an `argparse` parser | `verify_argument_parser()` |
| Verify | Verify Python `logging` | `verify_logging()` |
| Verify | Verify command-line programs | `verify_command_line()` |
| Python style | Context managers (`with`) | ✅ |
| Python style | Register formatters | `register_formatter()` |
| Python style | Inline approvals in docstrings | ✅ |
| Python style | Terminal diff reporter | `PythonNativeReporter` |
| Python style | Type hints (`py.typed`) | ✅ |
| Command line | Approve output from any program | `python -m approvaltests` ([docs](../../README.md#example-using-cli)) |
