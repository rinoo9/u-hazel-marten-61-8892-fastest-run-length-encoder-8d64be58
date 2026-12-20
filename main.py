from itertools import compress, repeat
from os import environ, listdir, makedirs, path

in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = listdir(in_dir)[0]
with open(path.join(in_dir, name), "rb") as handle:
    data = handle.read().rstrip(b"\r\n")

value = int.from_bytes(data, "little")
mask = (value ^ (value >> 8)).to_bytes(len(data), "little")
mask = mask.translate(bytes(0 if v == 0 else 1 for v in range(256)))
if b"\x00" * 256 in mask:
    counts = list(map(len, mask.split(b"\x01")[:-1]))
    raw = bytes(map(min, counts, repeat(255)))
else:
    raw = bytes(map(len, mask.split(b"\x01")[:-1]))
    counts = raw
buf = bytearray(2 * len(raw))
buf[0::2] = bytes(compress(data, b"\x01" + mask[:-1]))
buf[1::2] = raw.translate(bytes(49 + v if v < 9 else 48 for v in range(256)))
pieces = []
run_index = 0
byte_pos = 0
long_mask = raw.translate(bytes(1 if v >= 9 else 0 for v in range(256)))
for gap in map(len, long_mask.split(b"\x01")[:-1]):
    run_index += gap
    cut = 2 * run_index + 1
    pieces.append(buf[byte_pos:cut])
    pieces.append(str(counts[run_index] + 1).encode())
    byte_pos = cut + 1
    run_index += 1
pieces.append(buf[byte_pos:])
answer = b"".join(pieces)

makedirs(out_dir, exist_ok=True)
out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
with open(path.join(out_dir, out_name), "wb") as handle:
    handle.write(answer + b"\n")
