# SPDX-License-Identifier: MIT
"""One-line pancake recipe entry for make.fun.

Writes exactly one line (200 characters) to entry.txt in the output
directory: flour-to-buttermilk ratio, both leaveners with the acid,
a timed rest, pan heat, the bubble flip cue, and the whipped-white
trick folded in after resting for extra lift.
"""

import os

LINE = (
    "Mix 2c flour, 1T baking powder, ½t soda, 2T sugar, ½t salt; "
    "fold in 1¾c buttermilk, 1 yolk, 3T melted butter til lumpy, "
    "rest 10min, add whipped white, fry at 375F til bubbles "
    "pop/stay open, flip once."
)


def output_dir() -> str:
    """Output folder from the grader env, never from the cwd."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    assert "\n" not in LINE, "recipe must stay one line"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters"
    os.umask(0o022)
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
