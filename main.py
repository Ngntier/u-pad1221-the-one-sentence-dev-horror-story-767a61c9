"""Write the one-sentence dev horror entry to the output directory."""

import os


# The scare is not the page itself, but the signature-revenant: your own
# name already attached to both the incident and its supposed remedy.
ENTRY = (
    "The 3am page cleared before I woke, the production deploy bore my "
    "signature, the rollback bore my signature too, and security was "
    "already asking which of me to lock out first."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
