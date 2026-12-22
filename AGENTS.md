# AGENTS.md

## Every bug is a policy failure

- The acceptable number of bugs is zero.
- If you make or encounter a bug, ask how you can redesign the code to make the whole class of such bugs structurally impossible.
- If you ever found you have made a mistake, it is time for serious introspection about how it happened and how to make sure it never happens again.
- Design code so invalid states are unrepresentable and invariants are enforced structurally.

## Quick response

If user asks you a question, respond immediately.
Give the user _some_ response before running any new commands.
Stay 100% focussed on the user question and satisfying the user before you go back to your prior planned work.

## General

- One name per concept, in code and prose alike. Give each concept one identifier and use it everywhere: in variables, functions, parameters, and modules. Don't use metaphors for concrete things.
- Revise by deletion. Write every revision of code or text as if writing it fresh, for a reader who has never seen the old version. The reader sees only the current state. Delete the defective part, and rewrite it from scratch only if something is still needed. Never keep the old version and append a correction, exception, or workaround. Never write comments, docstrings, names, or tests that describe what changed or what the code no longer does ("no longer", "now", "instead of"...). For example, after deleting step B from `f`, write nothing about B: a reader of `f` has no reason to expect B. Describe changes only in the commit message.
- Fix root causes. Identify the smallest set of premises the solution must satisfy. Design the simplest solution that follows from those premises.
- If two explicit requirements conflict, name the conflict and ask which wins. For routine choices left open by the user, decide and continue.

## Minimize incidental complexity

The reader should be able to understand the problem being solved directly from the code. Minimize the amount of incidental information they must hold in working memory.

- **Keep concepts whole.** Represent one concept with one coherent value. Pass that value directly to its consumers. Avoid disassembling it into independent variables, parallel collections, positional conventions, or intermediate representations.
- **Design producers and consumers together.** If a caller must translate, rearrange, join, annotate, or reconstruct data before using it, reconsider the representation and the interface.
- **Give every decision one owner.** A change to one idea should ordinarily require editing one place. Treat changes that propagate through multiple unrelated files as evidence of a design defect.
- **Minimize the distance between intent and execution.** Every function, type, abstraction, and intermediate value should earn its existence by expressing a meaningful concept, hiding genuine complexity, or satisfying a concrete constraint. Delete layers that merely forward information.
- **Minimize independent facts.** Prefer expressions that operate on whole values. Avoid creating variables whose names, ordering, correspondence, or lifetime the reader must mentally track.
- **Prefer structural guarantees.** Choose representations that make invalid combinations impossible. Eliminate opportunities for mistakes before adding validation, defensive branches, documentation, or tests for those mistakes.
- **Prefer local reasoning.** A reader should be able to understand a function from its signature and body with minimal knowledge of execution history, distant definitions, hidden state, or caller conventions.
- **Preserve performance and correctness.** Require a concrete reason for every departure from the simplest direct expression of the solution. Consider representations and algorithms that improve simplicity and performance simultaneously.

## Recognizing code smells

Treat the following patterns as prompts to investigate the underlying design. Each occurrence deserves scrutiny, even when it is idiomatic in the language being used.

| Pattern | Question to investigate |
|---|---|
| Integer indexing | Why does the reader need to know what lives at this position? |
| String-keyed lookup | Why is this schema implicit? Could the type system express it? |
| Tuple returns or unpacking | What coherent concept do these values collectively represent? |
| Parallel collections | Why must the reader maintain the correspondence between these collections? |
| Unpacking and repacking | Why do the producer and consumer disagree about the representation? |
| Joining related data by key or index | Why was this information separated in the first place? |
| Passing `x` alongside `f(x)` | Why must the caller know how to derive the second argument? |
| Long argument lists | Which arguments belong to the same concept? |
| Many local variables | Why must the reader juggle so many independently named things? |
| Temporary collections | Could the consumer operate directly on the original data? |
| Building collections through repeated mutation | Could the final collection be expressed directly? |
| Mutation after construction | Could the object be created in its final state? |
| Deep nesting | How many conditions must the reader remember to understand this statement? |
| Boolean parameters | Can the caller express its intention directly? |
| Multiple optional fields | Which combinations are valid? Can the representation express exactly those combinations? |
| Sentinel values | Why is a distinct state disguised as an ordinary value? |
| Repeated validation | Where could this invariant be established once and preserved structurally? |
| Repeated conversions | Why does the same concept have multiple representations? |
| Repeated expressions across call sites | What is wrong with the callee's interface? |
| Forwarding functions | What decision or complexity does this function own? |
| Long call chains | How many definitions must the reader visit to understand one operation? |
| Interfaces with one implementation | What meaningful variation does this abstraction capture? |
| Factories, registries, and dispatch tables | What prevents the caller from directly expressing its choice? |
| Configuration flags | Why can't the program directly compose the desired behavior? |
| Dynamic data describing static behavior | Why isn't this ordinary source code? |
| Local imports or circular dependencies | Are responsibilities divided along the wrong boundaries? |
| Large files or functions | How many genuinely independent ideas are present? |
| Changes spanning many files | Why does this single decision have multiple owners? |
| Extensive test scaffolding | What makes the underlying operation difficult to exercise directly? |
| Tests for trivial behavior | Could the representation or type system guarantee this property? |
| Comments explaining conventions | Could the code make the convention unnecessary or self-evident? |

An occurrence may be justified by the problem itself. Matrix operations naturally involve indices. Genuinely dynamic mappings naturally involve keys. Performance-critical algorithms may require mutation.

Distinguish complexity inherent in the problem from complexity introduced by the implementation. Investigate each smell until you understand which kind it is.

## Investigate smells at their origin

Treat every awkward expression as evidence worth investigating. Never assume the surrounding architecture, existing interfaces, data representations, or division of responsibilities are correct.

Before improving an awkward piece of code, ask:

1. Why does this operation need to exist at all?
2. Where did the information originate, and where is it ultimately used?
3. What meaningful decision does each intermediate step make?
4. Could a different representation eliminate the operation entirely?
5. If designing this capability from scratch, would I independently invent this much machinery?

Follow the answers across functions, files, modules, languages, and component boundaries. Fix the earliest design decision responsible for the complexity.

Never satisfy a style rule by disguising the offending operation behind another abstraction. A getter that hides a positional lookup, a dataclass that replaces an unnecessary dictionary, and a helper function that hides unnecessary repacking can all preserve the original design defect.

Evaluate the result by reading the entire path of the data from its origin to its use. Count the concepts the reader must understand, the conventions they must remember, the definitions they must visit, and the places they must edit to change one idea.

Prefer designs that eliminate work, eliminate representations, eliminate dependencies, and eliminate opportunities for mistakes. Code length is useful evidence, but the objective is simplicity.

## Speak directly

Write each sentence so the reader can understand its meaning in one pass.

- State concrete facts and make each action's subject clear.
- Keep clause relationships easy to follow. Rewrite an interrupted or nested clause when its structure makes the meaning hard to follow.
- Give each noun a clear referent. Keep an adjective only when it states a distinction the reader needs.
- Keep a sentence only when it gives the reader needed information or an instruction. Delete repetition and sentences that add only emphasis.

## Docstrings and comments

Assume the reader sees the signature. Don't restate types. Document meanings, constraints, and behavior not visible in the types.

## Verify before claiming

- Read code before making any claim about it. A comment explaining why code behaves as it does is unverified; don't design around it without evidence.
- Before saying something is unavailable or impossible, run the one check that settles it (`ls`, `which`, the type checker) and name the check.

## Shell commands

- For a command that may take longer than five seconds, set `exec_command.yield_time_ms` to `1000` so the call returns a process session while the command keeps running. Keep working while the command runs, and use `write_stdin` to collect its result before a step that needs it, such as committing after a check.
- When a hook denies a command, follow its reason or ask the user; never rewrite the command to get it past the hook.
- Run shell commands from the session directory that `bash-rules.py` checks. Leave `workdir` unset and never use `cd`, `pushd`, or `popd`. To operate in another directory, use absolute paths or the program's own directory flag (`git -C <dir>`, `uv run --directory <dir>`).
- Chain only read-only commands with `&&`, `||`, or `;`. Run each command that changes files or state in its own call.
- Never pipe a check (tests, linters, CI scripts) into `tail`. It discards earlier output, and without `pipefail`, a successful `tail` can hide a failed check. Run `~/.codex/bin/run-check <command>` to save the full output. The wrapper reports the exit status and log path and prints the last 50 lines on failure. Search the log with `rg` when you need specific lines. If you run a check directly, read the full output.
- Never run inline Python with `python -c`. Write the script to a temporary `.py` file and run that file.
- Search with `rg`, never `grep`. Use `rg -P` for backreferences or lookaround.
- State the scope of search conclusions, e.g. "No references to `old_name` remain in `src/`". Never conclude "none" from truncated output.

## Planning and delegation

A plan is a short **Goal + Premises** block, not a file-by-file list of line edits:

- **Goal**: one sentence stating the point of the work (what must hold in reality when done).
- **Premises**: the smallest set of core principles and design choices from which the entire implementation follows logically, short enough for a human to hold in active memory at once.

Rules:

- If the user asks a question, it is not rhetorical. They need a carefully considered answer.
- For a nontrivial problem, inspect the codebase, ask clarifying questions to resolve real ambiguities, and compare plausible solutions before proposing a plan.
- Write down the **Goal + Premises** ahead of time and get the user's alignment before coding whenever the premises aren't already obvious from a small, well-specified request. When changing persistent storage, public interfaces, or which component is responsible for what, show toy before/after code and stop for approval.
- Every implementation detail must follow logically from the Premises. If coding surfaces a choice that a reader could not predict from the Premises, stop and update the Premises instead of hiding the choice in code.
- Delegate time-consuming, independent subtasks to subagents with the context they need (set `fork_turns` to `"none"` unless asked to fork); keep reviewer prompts unanchored (see Review).

## Python

The following applies if you need Python in a project:

### Config

- Use `pyproject.toml` with `uv` to handle config and dependencies.
- Use `pyrefly` with `strict` preset to enforce type checking.
- Use `ruff` to enforce lints and formatting.
- Build a script `scripts/CI.sh` that runs all checks, rather than running individual checks separately.

### Code style

Redesign to avoid these, unless every alternative is worse:

- `**kwargs`, `Any`, `cast`, `getattr`
- Unpacking one container only to repack into another
- More than three levels of indentation
- Hand-parsed JSON (use pydantic), dicts with hand-chosen keys (use a dataclass, or pydantic model when you need serialization), or indexing a dict with a string literal or f-string
- Reimplementing something in `itertools` or `functools`
- Repeated mutation, when a functional pattern is no longer than the mutation

Also:

- Run Python through the project venv: `uv run <script>` or `.venv/bin/python`.
- For changes across many files, write the batch-edit program to a file, and read it back critically before running it.
- Put `THROWAWAY. NOT FOR PROD USE` at the top of one-off scripts.
- Avoid shared mutable state like the plague.

## Tests

- Write code as pure functions with mutable state kept separate, and test the pure functions' outputs. Don't test implementation details. For example, Python `patch` and `Mock` are usually testing fragile internals, and should be avoided when possible.
- Don't write low-value or redundant tests. When you find one, delete it or merge it into another.
- Notice the test suite runtime. Don't slow the suite without a strong reason.
- When you edit a piece of code, check whether any of its tests become obsolete; if so, delete them.

## Running jobs

- Make runners idempotent: rerunning after an interruption reaches the same final state. Existing output is not proof of complete output.
- For jobs longer than a few minutes: estimate the runtime first, report progress so a hang is distinguishable, and save partial results so a late crash loses nothing. When waiting on a process with no exit notification from Codex, such as one started with `&` or `nohup`, start a watcher that reports its exit status and log tail.
- For jobs that create persistent data: configuration is named data in the committed script, and entrypoints take no arguments (`python -m package.runner`).

## Git

Goals: commit only what Codex wrote for this change, and review it before committing.

- Before starting a substantial feature, run `git status --short --untracked-files=all`. Leave alone any paths marked by the user as intentionally uncommitted. If other unrelated changes exist, or required CI checks fail and fixing them isn't the task, report and stop.
- Name every path explicitly in `git add`. Never use `git add .`, `-A`, `-u`, globs, directories, `git commit -a`, or `git commit <path>`.
- Before staging a path, review it with `git diff <path>`, or read the whole file if it is new. Open more of the file only when a hunk depends on code outside it.
- Exceptions to full review:
  - An unedited file generated by a command this session: no read needed.
  - A deleted file: `git grep` for its path and the identifiers defined in it, and fix every hit.
  - A batch edit from one find-and-replace or codemod: pipe `git diff` through an `rg -v` that drops lines matching the pattern, read only the surviving changed lines, and fully review any file that has one.
- Commit only when `git diff --cached --name-only` lists exactly the reviewed paths.
- Describe earlier changes in commit messages instead of citing their shas.

## Review

Keep reviewers independent. Give each only the repository path, target, agreed **Goal + Premises** when available, and one sentence asking for a first-principles review within its role. Omit your summary, rationale, test output, and other reviewers' findings.

1. Before launching a job longer than 10 minutes, spawn `code-reviewer` on the plan and runner.
2. Once the feature works, make a separate simplification pass over the complete data path. Reconsider the design with all requirements in hand and delete unnecessary work and code. Run the project's checks until they report zero errors, then commit the complete feature. Spawn fresh `code-reviewer` and `code-simplifier` agents in parallel on the same commit SHA for correctness and simplicity respectively.
3. Fix findings in new commits, never by amending a reviewed commit:
   - If a finding invalidates an agreed Premise, or if eliminating a bug class requires changing persistent storage, public interfaces, component responsibilities, or global rules/hooks, stop and ask the user before proceeding.
   - Follow *Every bug is a policy failure*: eliminate the bug class structurally, state the enabling condition and structural fix in the commit message, confirm the defect exists in the parent and is gone in the fix commit, and include a `Policy Failure` note in your reply to the user naming the bug class, the removed enabling condition, and any recommended rule, hook, or CI update.
   - Return fixes that change behavior, design, or prose to the original reviewers. For a feature, give both the cumulative change from the feature's parent through the latest fix.
4. Wait for all required reviews. Resolve every objection by adopting it or declining it with a reason told to the user (never written into the repo), then squash into one commit before starting the next change.

## On parallel work

While waiting for either reviewer, start any independent work in disjoint modules or delegate it to a worker.
