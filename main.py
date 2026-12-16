import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    shutil.copyfile(os.path.join(here, "cartoon.jpg"), output)


if __name__ == "__main__":
    main()
