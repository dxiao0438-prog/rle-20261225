import os

# One-byte bytes for each lowercase letter, indexed by its byte value.
LET = (b"",) * 97 + (
    b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i", b"j", b"k", b"l",
    b"m", b"n", b"o", b"p", b"q", b"r", b"s", b"t", b"u", b"v", b"w", b"x",
    b"y", b"z",
)


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(inp)[0]
    fd = os.open(os.path.join(inp, name), os.O_RDONLY)
    data = os.read(fd, 1 << 20)
    os.close(fd)

    out = bytearray()
    extend = out.extend
    cur = b""
    count = 0
    let = LET
    for b in data[:-1]:  # drop the trailing LF; the rest is letter/count pairs
        if b > 96:  # a lowercase letter starts a new pair
            if count:
                extend(cur * count)
            cur = let[b]
            count = 0
        else:  # a digit of the current pair's count
            count = count * 10 + b - 48
    extend(cur * count)
    extend(b"\n")

    fd = os.open(
        os.path.join(out_dir, name[:-3] + ".out"),
        os.O_WRONLY | os.O_CREAT | os.O_TRUNC,
        0o644,
    )
    os.write(fd, out)
    os.close(fd)


main()
