import sys
from pathlib import Path
from colorama import init, Fore, Style

init(autoreset=True)


def print_directory_structure(path, indent=""):
    for item in path.iterdir():
        if item.is_dir():
            print(indent + Fore.BLUE + f"[DIR] {item.name}")
            print_directory_structure(item, indent + "   ")
        else:
            print(indent + Fore.GREEN + f"[FILE] {item.name}")


def main():
    if len(sys.argv) < 2:
        print("Error: directory path is required.")
        return

    directory_path = Path(sys.argv[1])

    if not directory_path.exists():
        print("Error: path does not exist.")
        return

    if not directory_path.is_dir():
        print("Error: provided path is not a directory.")
        return

    print(Fore.YELLOW + f"Directory structure of: {directory_path}\n")
    print_directory_structure(directory_path)


if __name__ == "__main__":
    main()
