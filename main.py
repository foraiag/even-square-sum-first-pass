"""Sum the squares of the even integers in the input.

Grader contract: every ``*.in`` file in the input directory (``/input``
by default) produces a matching ``*.out`` file in the output directory
(``/output`` by default) containing the exact sum as decimal text plus a
trailing newline.  The environment variables ``MAKEFUN_INPUT_DIR`` and
``MAKEFUN_OUTPUT_DIR`` override those directories for local runs.

Algorithm: split the raw bytes on arbitrary whitespace, decide each
token's parity from its last byte (the units digit) so odd integers are
never parsed at all, and convert only the even tokens with Python's
exact arbitrary-precision ``int`` before squaring and summing.  This
keeps huge values exact and tolerates a missing final newline.
"""

import os


def solve(data):
    """Return the sum of squares of the even integers in ``data`` bytes."""
    total = 0
    parse_int = int  # local binding: avoids a global lookup per even token
    for token in data.split():
        # token[-1] is the units digit as a byte value; even digits are
        # even bytes, so the low bit alone decides parity, sign included.
        if not token[-1] & 1:
            value = parse_int(token)
            total += value * value
    return total


def main():
    """Process every ``.in`` file into its matching ``.out`` file."""
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in sorted(os.listdir(input_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(input_dir, name), "rb") as handle:
            answer = solve(handle.read())
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "w") as handle:
            handle.write(f"{answer}\n")


if __name__ == "__main__":
    main()
