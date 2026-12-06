# Call the Bitcoin number: a definite level plus one causal sentence.
# The cascade flushed leveraged longs and crowded shorts; reclaiming
# $45,000 forces covering toward $47,200, about 8% above $43,700.

import os
import pathlib

CALL = (
    "$47,200 at 00:00 UTC on 8 December 2026: after the "
    "$59,000-to-$42,000 cascade flushed leveraged longs and left shorts "
    "crowded, spot dip-buying reclaims $45,000, triggering "
    "short-covering that squeezes Bitcoin about 8% above $43,700 before "
    "fresh sellers defend $48,000."
)


def emit() -> None:
    assert CALL.strip()
    assert "\n" not in CALL
    assert 1 <= len(CALL) <= 280
    # One definite number, one reasoning sentence ending in a full stop.
    assert CALL.startswith("$47,200 at 00:00 UTC on 8 December 2026:")
    assert CALL.endswith(".") and CALL.count(".") == 1
    directory = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(CALL, encoding="utf-8")
    print(CALL)


if __name__ == "__main__":
    emit()
