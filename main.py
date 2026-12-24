"""Sum the squares of the even integers in the input line.

The grader mounts one case at a time: the line is the only ``.in`` file in
the input directory and the answer goes to the matching ``.out`` file in
the output directory.  ``MAKEFUN_INPUT_DIR`` / ``MAKEFUN_OUTPUT_DIR``
override those directories for local grading, where nothing is mounted at
``/input`` and ``/output``.

Parity is read from each token's last byte (the units digit) before any
conversion, so odd integers -- including ones with 1,000 digits -- are
never parsed.  Even integers go through Python's exact ``int``, so values
far beyond 64 bits square and sum exactly.  Splitting on arbitrary
whitespace also tolerates a missing final newline.
"""

import os


def solve(data):
    total = 0
    for token in data.split():
        # token[-1] is the units digit as a byte; even digits are even
        # bytes, so the low bit alone decides parity, sign included.
        if not token[-1] & 1:
            value = int(token)
            total += value * value
    return total


def main():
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
