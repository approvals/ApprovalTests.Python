# Feature Map

A high-level map of what ApprovalTests.Python can do, from the user's point of view.
(`approval_utilities` is not covered here yet.)

Features are split into two groups:

- **Generic**: features that exist in several ApprovalTests ports, such as Java, C#, C++, and Node.
- **Python**: features that only make sense in Python.

## Generic

### Verifying results

- **Verify text or objects**: `verify()` saves the result and compares it to the approved file.
- **Verify JSON**: `verify_as_json()` formats objects as readable JSON.
- **Verify XML**: `verify_xml()` pretty-prints XML.
- **Verify HTML**: `verify_html()` pretty-prints HTML.
- **Verify binary data**: `verify_binary()` approves images or other binary files. See [Verify binary data](../how_to/verify-binary.md).
- **Verify an existing file**: `verify_file()` approves a file that is already on disk.
- **Verify exceptions**: `verify_exception()` approves the exception that code throws.
- **Verify a list of items**: `verify_all()` approves many values in one file. See [Test a variety of values](../how_to/test_a_variety_of_values.md).
- **Markdown tables**: show inputs and outputs side by side. See [MarkdownTables](markdown_table.md).
- **Storyboards**: show how something changes over time, frame by frame. See [Storyboard](storyboard.md).
- **Run a command and approve it**: `verify_executable_command()` approves a command, and lets you run it to see its result.
- **Custom verify methods**: build your own `verify_*` functions. See [Create a custom verify method](../how_to/create_custom_verify_methods.md).

### Combinations

- **All combinations**: `verify_all_combinations()` tests every mix of inputs in one approval. See [Test combinations of inputs](../how_to/test_combinations_of_inputs.md).
- **Labeled combinations**: `verify_all_combinations_with_labeled_input()` names each input in the output.
- **Pairwise combinations**: `verify_best_covering_pairs()` covers every pair of inputs with fewer cases.

### Logs and output

- **Simple logger**: log what code does and approve the log. See [SimpleLogger](simple_logger.md) and [Test logs](../how_to/test_logs.md).
- **Log method parameters**: see [Log method parameter values](../how_to/log_method_parameter_values.md).
- **Verify logs and results together**: see [Verify both logs and results](../how_to/verify_both_logs_and_results.md).

### Scrubbers

Remove values that change on every run, such as dates and ids. See [Scrubbers](scrubbers.md).

- **Date scrubbing**: recognizes many date formats. See [Scrub dates](../how_to/scrub_dates.md).
- **GUID scrubbing**
- **Regex scrubbing**: `create_regex_scrubber()`
- **Line scrubbing**: remove lines that contain some text.
- **Combine scrubbers**: `combine_scrubbers()`

### Options

One fluent object to customize a verify call. See [Options](options.md).

- Set the reporter, scrubber, namer, comparator, and file extension.
- Add extra information to the file name.

### Inline approvals

- **Keep the approved result inside the test**, instead of in a separate file. See [Inline approvals with parse input](../how_to/inline_approvals_with_parse_input.md).
- **Modes**: automatic, semi-automatic, and semi-automatic with the previous result.
- **Parse input**: turn the inline text into test inputs, with one or more parameters.

### Naming approved files

- **Automatic names** based on the test class and method. See [Namer architecture](../explanation/namer_architecture.md).
- **Several approvals in one test** using scenario names. See [Multiple approvals per test](../how_to/multiple_approvals_per_test.md).
- **Templated custom namer**: control where files go and what they are called. See [Use a templated custom namer](../how_to/use_a_templated_custom_namer.md).
- **Approved files folder**: set a subdirectory with `approvaltests_config.json`. See [Configuration](../configuration.md).

### Reporters

What happens when a test fails. See [Select a reporter](../how_to/select_a_reporter.md) and [Intro to reporters](../tutorial/intro-to-reporters.md).

- **Diff tools**: open the received and approved files in a diff tool.
- **Default reporter** that finds a working diff tool. See [How the default reporter works](how_the_default_reporter_works.md).
- **Front-loaded reporters**: a reporter that runs before the normal one, such as on a build server. See [Use front-loaded reporters](../how_to/use_front_loaded_reporters.md).
- **Choose a reporter with an environment variable**. See [Use the environment variable reporter](../how_to/use_environment_variable_reporter.md).
- **IntelliJ / PyCharm reporter**. See [Use the IntelliJ reporter](../how_to/use_the_intellij_reporter.md).
- **AI coding agent reporter**: shows failures in a way coding agents can act on.
- **Clipboard reporters**: copy the command that approves the result.
- **Auto-approve**: approve the result right away.
- **Quiet and multiple reporters**: report nothing, or combine reporters.
- **Custom reporters**. See [Create a custom reporter](../how_to/create_a_custom_reporter.md).

### Approval workflow

- **Approve all failing tests** in one step with the common `approve_all` script.
- **Find abandoned approved files** that no test uses any more, with the common `remove_abandoned_files` script.
- **Assert against a file**: `assert_against_file()` compares to any file path.

## Python

### Test frameworks

- **pytest**: works out of the box, and follows your `python_functions` naming settings.
- **unittest**: works with `unittest.TestCase`.

### Python-specific verifies

- **Verify an `argparse` parser**: `verify_argument_parser()` approves the help text of a command-line parser.
- **Verify Python `logging`**: `verify_logging()` approves what code writes to the standard `logging` module.
- **Verify command-line programs**: `verify_command_line()` and `verify_command_line_with_inputs()`.

### Python style

- **Context managers**: use `with` for storyboards and logging, so the result is verified when the block ends.
- **Register formatters**: `register_formatter()` tells `verify()` how to show your own types.
- **Inline approvals in docstrings**: the approved result lives in the test's docstring.
- **Python-native reporter**: `PythonNativeReporter` prints the diff in the terminal, with no diff tool.
- **Type hints**: the package ships `py.typed`, so mypy and other type checkers can check your calls.

### Command line

- **`python -m approvaltests`**: approve output from any program, without writing a Python test. See the [README](../../README.md#example-using-cli).
