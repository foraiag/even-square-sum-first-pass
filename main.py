"""Sum the squares of the even integers in the grader input file.

The grader places a single ``.in`` file in ``/input`` and expects the
answer in a ``.out`` file with the same stem in ``/output``.  The
``MAKEFUN_INPUT_DIR`` and ``MAKEFUN_OUTPUT_DIR`` environment variables
override those directories.

The input is one line of space-separated decimal integers (possibly
negative, up to 1000 digits each, up to 500 thousand of them).  The
output is the exact decimal sum of the squares of the even integers
only, on a single line.

Parity is decided from the last digit byte of each token before any
conversion, so odd integers are never parsed.
"""

import os


def solve() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    input_name = None
    for name in os.listdir(input_dir):
        if name.endswith(".in"):
            input_name = name
            break
    if input_name is None:
        return

    with open(os.path.join(input_dir, input_name), "rb") as f:
        data = f.read()

    total = 0
    parse_int = int
    for token in data.split():
        # '0' is byte 48 (even), '1' is 49 (odd), and so on, so the
        # parity of the last byte is the parity of the last digit.
        if not token[-1] & 1:
            n = parse_int(token)
            total += n * n

    os.makedirs(output_dir, exist_ok=True)
    output_name = input_name[:-3] + ".out"
    with open(os.path.join(output_dir, output_name), "w") as f:
        f.write(str(total))
        f.write("\n")


def main() -> None:
    solve()


if __name__ == "__main__":
    main()
