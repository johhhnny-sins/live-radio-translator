"""Logic only, no sound card and no download. uv run --with numpy tests/test_radio.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import numpy as np
import radio as r
assert len(r.to_16k(np.zeros(48000, np.float32), 48000)) == 16000
got = list(r.pieces([np.arange(i, i + 7) for i in range(0, 35, 7)], size=10))
assert [len(g) for g in got] == [10, 10, 10] and np.concatenate(got).tolist() == list(range(30))   # nothing lost or repeated
assert [len(g) for g in r.pieces([np.zeros(25)], size=10)] == [10, 10]
r.lines.extend([(1000.0, "bg", "old"), (1500.0, "bg", "new")])
assert "new" in r.last(5, now=1600.0) and "old" not in r.last(5, now=1600.0)
print("ok")
