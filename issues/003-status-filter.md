# Issue 003: Filter tasks by status

## Problem

The stationery shop owner needs to focus on work with a particular status.

## Example

Given the sample tasks, filtering by pending returns tasks 1 and 4,
in their original order.

## Scope

Add a reusable Python function:

    filter_tasks(tasks, status=None)

Do not add a web interface, API endpoint, database, or dependency.

## Acceptance criteria

- [ ] No status filter returns all tasks in a new list.
- [ ] pending, in_progress, and done are accepted filters.
- [ ] Matching tasks retain their original order.
- [ ] A valid filter with no matches returns an empty list.
- [ ] Empty input returns an empty list.
- [ ] An unknown filter raises ValueError, even for empty input.
- [ ] Filtering does not change the input tasks.
- [ ] Existing summary behavior and its four tests remain unchanged.

## Verification

Run from the project root with the virtual environment active:

    python -m unittest discover -s tests -v
    python -m backend.summary
