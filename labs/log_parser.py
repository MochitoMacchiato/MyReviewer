from contextlib import contextmanager
import functools
import time


VALID_LEVELS = ["INFO", "WARN", "ERROR"]

#
def parse_line(line):
    line = line.rstrip()
    parts = line.split(" ", maxsplit=3)

    if len(parts) != 4:
        return None
    if parts[2] not in VALID_LEVELS:
        return None

    timestamp = f"{parts[0]} {parts[1]}"
    return {
        "timestamp": timestamp,
        "level": parts[2],
        "message": parts[3]
    }

# print(parse_line("2026-10-08 09:15:01 INFO"))

@contextmanager
def open_log(path):
    file = open(path)
    try:
        yield file
    finally:
        file.close()


def stream_lines(path):
    with open_log(path) as f:
        for line in f:
            yield line.rstrip("\n")


def timed(fn):
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            print(f"{fn.__name__} took {time.perf_counter() - start:.4f}s")
    return wrapper



@timed
def summarize(path):
    counts = {"INFO": 0, "WARN": 0, "ERROR": 0, "skipped": 0}
    
    for line in stream_lines(path):
        record = parse_line(line)
        if record is None:
            counts["skipped"] += 1
        else:
            counts[record["level"]] += 1
    return counts

if __name__ == "__main__":
    print(summarize(r"labs\sample.log"))
