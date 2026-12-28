import os

# A late reply excuse with a calendar problem: the message
# sat so long it nearly celebrated a birthday.
LINE = "Sorry for the delay—I intended to reply before the message developed a birthday."
LINE = " ".join(LINE.split())
assert LINE and len(LINE) <= 160, len(LINE)
assert LINE == LINE.strip() and "  " not in LINE
assert LINE.endswith("birthday."), "the calendar punchline lands last"
assert LINE.startswith("Sorry for the delay")
payload = LINE.strip() + "\n"
assert payload.count("\n") == 1
os.makedirs("/output", exist_ok=True)
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(payload)
os.replace(tmp_path, "/output/entry.txt")
with open("/output/entry.txt", "rb") as f:
    assert f.read() == payload.encode("utf-8")
