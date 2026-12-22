from pathlib import Path

ENTRY = "I didn't jam, I paused for dramatic effect — even I need a moment before printing your 47-page 'quick document.'"

assert 1 <= len(ENTRY) <= 160
assert "\n" not in ENTRY

output_path = Path("/output/entry.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(ENTRY + "\n", encoding="utf-8")
print(ENTRY)
