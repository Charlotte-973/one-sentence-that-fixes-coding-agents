#!/usr/bin/env python3
import os

"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line to /output/entry.txt.

Candidate lines drafted and duelled against the judge brief
(on-subject > pasteable precision > closes a skipped loop >
short/memorable > reads as a fix, not advice):

  A. Hallucinated API (133 chars):
     "Before calling any library function, verify its real name,
     arguments, and return value in the installed docs or source
     -- never guess."
     Strong and precise, but the verification loop is the failure
     mode engineers see agents skip most visibly.

  B. Verification loop (118 chars, DRAFT):
     "Do not say a task is done until its tests have run and passed;
     run them, read the output, and fix every failure first."
     Winner of the duel: the judge brief itself names "running the
     test before declaring done" as the example of closing a loop,
     and every engineer has pasted this fix after an agent claimed
     "done" without running anything.

  C. Silent regression (122 chars):
     "After every change, run the affected tests and report exactly
     what passed and what failed -- never claim it works untested."
     Close to B, but the reporting duty dilutes the action; B's
     "fix every failure" is the sharper loop-closer.

  D. Over-engineering (103 chars):
     "Build only what the task asks for; delete any abstraction,
     helper, or option this change does not need."
     Reads as a style preference, and "delete any abstraction" is
     risky to paste verbatim.

  E. Unconfirmed facts (102 chars):
     "If you could not verify a claim, say so and name what is
     unconfirmed instead of presenting it as fact."
     Reads as generic honesty advice every prompt already carries.

REVISION (required pass on the winning draft B):
  - "Do not say" -> "Never declare": stronger imperative, true
    system-prompt register.
  - trailing "first" -> "before reporting success": names the exact
    moment the loop closes (the report) instead of a filler word.
  - Result (137 chars): the line below.
"""

# The winning line is pasted verbatim into a coding agent's system prompt.
LINE = (
    "Never declare a task done until its tests have run and passed; "
    "run them, read the output, and fix every failure before "
    "reporting success."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
