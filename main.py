"""Do Not Bring the Gnome — one-line mom text entry for make.fun."""

import os

# Mom's first text: autocorrect turned "come home" into "come gnome",
# and she has decided to roll with it — milk yes, gnome no.
TEXT = "ok i am texting now. why did it change 'come home' to 'come gnome'. anyway bring milk and do not bring the gnome."


def entry_path():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main():
    with open(entry_path(), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
