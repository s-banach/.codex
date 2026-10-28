"""Rule for `bash-rules.py`: deny a `git commit` that runs after another command in the same Bash call.

AGENTS.md requires Codex to commit only when `git diff --cached --name-only` lists exactly the paths it reviewed.
The commit must run as the first command of its call.
A command substitution in the commit's arguments also runs before the commit, so it counts unless it runs a program in `PRINTING_PROGRAMS` without output redirection.
Commands after the commit (`git commit -m x && git log -1`) cannot change what it commits, so they are left alone.
"""

import re

from shell_parsing import ARITHMETIC, iter_arguments, program_name, resolve_head

# Programs allowed in command substitutions when the segment has no output redirection.
PRINTING_PROGRAMS = {"cat", "echo", "printf", "mktemp"}

OUTPUT_REDIRECTION = re.compile(r"'[^']*'|\"(?:[^\"\\]|\\.)*\"|\\.|" + ARITHMETIC.pattern + r"|(?P<output>>)", re.DOTALL)

# git options before the subcommand that take the next argument as their value.
GIT_VALUE_OPTIONS = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--config-env", "--attr-source"}


def git_subcommand(args):
    """Return the git subcommand in these arguments to `git`, skipping git's own options, or None."""
    return next((arg for arg in iter_arguments(args, GIT_VALUE_OPTIONS) if not arg.startswith("-")), None)


def is_commit(word, args):
    """True when the command word and arguments run `git commit`."""
    return word is not None and program_name(word) == "git" and git_subcommand(args) == "commit"


def counts_as_command(segment):
    """Count every nonblank segment except a command substitution that runs a program in `PRINTING_PROGRAMS` without output redirection."""
    word, _ = resolve_head(segment.text)
    printing = word is not None and program_name(word) in PRINTING_PROGRAMS
    writes_output = any(match.group("output") for match in OUTPUT_REDIRECTION.finditer(segment.text))
    return bool(segment.text.strip()) and not (segment.inside_substitution and printing and not writes_output)


def verdict(segments, cwd):
    """Return the reason the command is denied, or None."""
    commands = [segment.text for segment in segments if counts_as_command(segment)]
    if not any(is_commit(*resolve_head(text)) for text in commands[1:]):
        return None
    return (
        "`git commit` runs after another command in this call, so it commits a state Codex has not checked. "
        "Run the other commands in their own call, confirm that `git diff --cached --name-only` lists exactly the reviewed paths, "
        "then run `git commit` as the first command of a new call."
    )
