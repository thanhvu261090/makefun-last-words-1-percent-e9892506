"""Last Words at One Percent — make.fun entry.

Writes the dying battery's last line to /output/entry.txt.
Stdlib only.
"""

import os

LINE = (
    "I held 1% for forty minutes out of pure spite and you burned it "
    "on TikTok. Tell the charger I forgive it — goodbye."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
