import os


ENTRY_TEXT = "$57.42 — SOL's triple-tested $58.58 floor finally cracks: a -17% weekly slide and stacked long liquidations sweep the stops before any real bid returns."


def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 180
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
        output_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
