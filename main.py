import os

ENTRY_TEXT = (
    "$55,100 at 14:00 UTC on 5 Dec. Half the $8,400 flush "
    "($59,300 to $50,923 on $122B, 4x the $30B norm; "
    "90% of $2B liquidated was longs) is $55,100. "
    "Forced sellers are gone; shorts paying negative funding "
    "cover into the weekend, toward the $56k shelf. "
    "Under $50,900 hourly, void."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
