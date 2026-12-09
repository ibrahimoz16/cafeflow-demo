Run from the repository root:

```bash
pip install playwright
python -m playwright install chromium
python tests/smoke.py
```

If using an installed Chromium binary, set `CHROMIUM_EXECUTABLE` to its path. The test uses in-memory browser content and writes screenshots to a temporary folder. The committed screenshots are the original portfolio demo captures.
