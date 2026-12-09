from pathlib import Path

from log_parser import open_log, parse_line, stream_lines, summarize

SAMPLE = str(Path(__file__).parent / "sample.log")

# ---- parse_line (6) ----
good = "2026-10-08 09:16:12 ERROR Database connection failed"
expected = {
    "timestamp": "2026-10-08 09:16:12",
    "level": "ERROR",
    "message": "Database connection failed",
}
assert parse_line(good) == expected
assert parse_line(good + "\n") == expected
assert parse_line("") is None
assert parse_line("garbage") is None
assert parse_line("2026-10-08 09:24:00 DEBUG ignored") is None
assert parse_line("2026-10-08 09:15:01 INFO") is None

# ---- open_log (3) ----
with open_log(SAMPLE) as f:
    f.readline()
assert f.closed

raised = False
try:
    with open_log(SAMPLE) as f:
        raise ValueError("boom")
except ValueError:
    raised = True
assert raised          # the error still reached the caller
assert f.closed        # and the file was closed anyway

raised = False
try:
    with open_log("does_not_exist.log"):
        pass
except FileNotFoundError:
    raised = True
assert raised

# ---- stream_lines (3) ----
gen = stream_lines(SAMPLE)
lines = list(gen)
assert lines[0] == "2026-10-08 09:15:01 INFO Server started"
assert len(lines) == 14
assert list(gen) == []      # the same generator is exhausted

# ---- summarize (2) ----
assert summarize(SAMPLE) == {"INFO": 5, "WARN": 2, "ERROR": 5, "skipped": 2}
assert summarize.__name__ == "summarize"

print("all checks passed")