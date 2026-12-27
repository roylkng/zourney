import pathlib, sys
done, nxt = sys.argv[1], sys.argv[2]  # e.g. "7.64" and "rv.07.065.01"
for p in ["docs/session-log.md", "docs/TODO.md"]:
    t = pathlib.Path(p).read_text()
    # update the "RV 7.1–7.NN are done" range
    import re
    t = re.sub(r"RV 7\.1–7\.\d+ are done", f"RV 7.1–{done} are done", t)
    # the stale "Continue from `rv...`" line: replace the first rv. id below the
    # Mandala 7 bullet only — the checkpoint line at top is already synced.
    parts = t.split("Continue from")
    if len(parts) == 2:
        head, tail = parts
        tail = re.sub(r"`rv\.\d+\.\d+\.\d+`", f"`{nxt}`", tail, count=1)
        t = head + "Continue from" + tail
    pathlib.Path(p).write_text(t)
    print(p, "->", done, nxt)
