# This file intentionally contains issues that Ruff fixes automatically.
# Commit it once to see the pre-commit hook fix the file and stop the commit.

# E401: two imports on one line.
# F401: `sys`, `os` and `json` are never used.
# I001: the imports are not sorted.
# Ruff removes all three unused imports.


# F541: the f-string has no `{placeholders}`.
# Ruff changes it to a normal string.
def greet(name):
    return "Hello, " + name + "!"


# Formatting: missing spaces and extra spaces.
# `ruff format` adds the spaces after commas and around `=` and `+=`, and
# removes the extra space before the colon.
def total(numbers):
    result = 0
    for number in numbers:
        result += number
    return result


# Formatting: single quotes and extra spaces inside brackets.
# `ruff format` uses double quotes and removes the extra spaces.
if __name__ == "__main__":
    print(greet("Oscar"))
    print(total([1, 2, 3]))
