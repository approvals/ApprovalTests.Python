# Line Scrubber Removes Every Matching Line

## Purpose
`create_line_scrubber` and `scrub_lines_containing` should remove all lines that contain the given text.

## Behavior
1. Every line containing the text is removed, including matching lines that are next to each other.
2. Lines that don't contain the text are kept, in their original order.
3. `create_line_scrubber` calls `scrub_lines_containing`, so one fix covers both.

## Example
Removing lines containing `remove` from:
```
line 1
remove me
remove me too
line 2
```
should give:
```
line 1
line 2
```
