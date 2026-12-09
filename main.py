import os


text = "$57.42 — SOL's triple-tested $58.58 floor finally cracks: a -17% weekly slide and stacked long liquidations sweep the stops before any real bid returns."
assert 1 <= len(text) <= 180

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
    output_file.write(text)
