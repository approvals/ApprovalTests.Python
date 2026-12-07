# `register_formatter` Unregisters After a Failure

## Purpose
`register_formatter` should only affect the code inside its `with` block, even when that code fails.

Today the formatter is removed only when the block finishes normally. If the block raises (for example, a failing `verify`), the formatter stays registered and changes the output of later tests.

## Behavior
1. The formatter is removed when the `with` block ends, whether it finishes normally or raises.
2. The exception from the block still reaches the caller, unchanged.

## Example
```python
with register_formatter(MyFormatter()):
    verify(data)  # fails with ApprovalException

# MyFormatter is no longer registered
```
