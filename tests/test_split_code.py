from approval_utilities.utilities.multiline_string_utils import remove_indentation_from
from approvaltests import Options, verify_all
from approvaltests.inline.split_code import SplitCode


def test_splitting_code() -> None:
    code_list = [
        '''
        def other_code():
        \tpass
        def testy_mctest():
        \t"""
        \tApproved: test_inline_approvals.py
        \tReceived:test_inline_approvals.recieved.txt
        \t"""
        \tverify(greeting(), options = Options().inline())
            
        def greeting():
        \t# start of greeting() method
        \treturn "using tabs"
        ''',
        """
        def other_code():
        \tpass
        def testy_mctest():
        \t'''
        \tApproved: test_inline_approvals.py
        \tReceived:test_inline_approvals.recieved.txt
        \t'''
        \tverify(greeting(), options = Options().inline())

        def greeting():
        \t# start of greeting() method
        \treturn "using tabs"
        """,
        '''
        def other_code():
            pass
        def testy_mctest():
            """
            Approved: test_inline_approvals.py
            Received:test_inline_approvals.recieved.txt
            """
            verify(greeting(), options = Options().inline())
            
        def greeting():
            # start of greeting() method
            return "using spaces instead of tabs"
        ''',
        """
        def other_code():
            pass
        def testy_mctest():
            verify(greeting(), options = Options().inline())

        def greeting():
            # start of greeting() method
            return "not using docstring"
        """,
    ]
    verify_all(
        "splitting code",
        code_list,
        lambda code: str(
            SplitCode.on_method(remove_indentation_from(code), "testy_mctest")
        ),
    )


def test_splitting_code_edge_cases() -> None:
    cases = [
        (
            "Multi-line signature",
            '''
            def testy_mctest(
                    self,
            ):
                """
                old
                """
                verify()
            ''',
        ),
        (
            "Async method",
            '''
            async def testy_mctest():
                """
                old
                """
                verify()
            ''',
        ),
        (
            "One-line docstring",
            '''
            def testy_mctest():
                """old"""
                verify()
                return 1
            ''',
        ),
        (
            "Same method name in two classes",
            '''
            class A:
                def testy_mctest(self):
                    """
                    old
                    """
                    verify(1)

            class B:
                def testy_mctest(self):
                    """
                    other
                    """
                    verify(2)
            ''',
        ),
    ]

    def describe(case: tuple[str, str]) -> str:
        title, raw_code = case
        code = remove_indentation_from(raw_code)
        split = SplitCode.on_method(code, "testy_mctest")
        return (
            f"## {title}\n\n"
            f"### Input\n\n{python_block(code)}\n"
            f"### Before\n\n{python_block(split.before_method)}\n"
            f"### After\n\n{python_block(split.after_method)}\n"
            f"### Tab\n\n`{split.tab!r}`\n"
        )

    verify_all(
        "# Splitting code edge cases",
        cases,
        describe,
        options=Options().for_file.with_extension(".md"),
    )


def python_block(code: str) -> str:
    return f"```python\n{code}\n```\n"
