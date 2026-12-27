import os

LINE = (
    "Sorry, Bu Ratna, I nodded along to your budget slide until my forehead "
    "signed it. The ink on my brow is the most honest approval I've given "
    "all year."
)
assert 1 <= len(LINE) <= 160


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "output"])
    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
