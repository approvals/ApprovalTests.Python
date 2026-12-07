# `register_formatter` Unregisters After a Failure

## Purpose
`register_formatter` should only affect the code inside its `with` block, even when that code fails.

## Behavior
1. The formatter is removed when the `with` block ends, whether it finishes normally or raises.
2. The exception from the block still reaches the caller, unchanged.

## Example
```python
with register_formatter(MyFormatter()):
    verify(data)  # fails with ApprovalException

# MyFormatter is no longer registered
```
