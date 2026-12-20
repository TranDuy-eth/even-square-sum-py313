import os
import sys


def main() -> None:
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)

    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    in_name = next((f for f in os.listdir(input_dir) if f.endswith(".in")), None)
    if in_name is None:
        raise FileNotFoundError(f"No .in file found in {input_dir}")

    in_path = os.path.join(input_dir, in_name)
    out_path = os.path.join(output_dir, in_name[:-3] + ".out")

    fd = os.open(in_path, os.O_RDONLY)
    try:
        size = os.fstat(fd).st_size
        if size > 0:
            chunks = []
            remaining = size
            while remaining > 0:
                chunk = os.read(fd, remaining)
                if not chunk:
                    break
                chunks.append(chunk)
                remaining -= len(chunk)
            data = chunks[0] if len(chunks) == 1 else b"".join(chunks)
        else:
            data = b""
    finally:
        os.close(fd)

    if data.startswith(b"\xef\xbb\xbf"):
        data = data.lstrip(b"\xef\xbb\xbf")

    int_ = int
    total = 0
    for tok in data.split():
        if not (tok[-1] & 1):
            x = int_(tok)
            total += x * x

    os.makedirs(output_dir, exist_ok=True)
    out_bytes = f"{total}\n".encode("ascii")
    out_fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        view = memoryview(out_bytes)
        written = 0
        while written < len(out_bytes):
            written += os.write(out_fd, view[written:])
    finally:
        os.close(out_fd)


if __name__ == "__main__":
    main()
