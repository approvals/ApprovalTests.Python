# Line Scrubber Removes Every Matching Line

## Purpose
`create_line_scrubber` and `scrub_lines_containing` should remove all lines that contain the given text.

Today they miss a matching line that comes directly after a removed line, because they remove lines from a list while looping over it.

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
Today `remove me too` is left in.

## Compatibility
Anyone whose approved file contains a line that should have been removed will see that test fail once, and needs to re-approve it.
