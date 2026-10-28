"""PreToolUse hook for Bash: deny a command that breaks any rule in `RULES`, giving the reason from every rule it breaks.

Reads the hook input JSON on stdin and writes a PreToolUse decision on stdout.
Every rule lives in one hook, so each Bash call starts one Python process and parses the command once.
Each rule module has a `verdict(segments, cwd)` that returns the reason it denies the command, or None.
"""

import no_cd
import no_chained_commit
import no_grep
import no_python_outside_venv
from shell_parsing import deny, read_input, split_segments

RULES = (no_grep, no_python_outside_venv, no_cd, no_chained_commit)

# Ends every denial, since a command rewritten only to get past a rule breaks the rule all the same.
ON_DENIAL = "Follow each reason above or ask the user; never rewrite the command to get it past the hook."


def main():
    tool_input, cwd = read_input()
    segments = split_segments(tool_input.get("command") or "")
    reasons = [reason for rule in RULES if (reason := rule.verdict(segments, cwd))]
    if reasons:
        deny("\n".join([*reasons, ON_DENIAL]))


if __name__ == "__main__":
    main()
