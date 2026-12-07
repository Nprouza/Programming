"""VS Code play-button entry point for the windowed tree animation."""

from pathlib import Path
import subprocess


def main():
    animation = Path(__file__).with_name("tree.pyw")
    subprocess.run(
        ["open", "-a", "Python Launcher", str(animation)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


if __name__ == "__main__":
    main()
