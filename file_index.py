"""Small filename search utility using the Python standard library."""
import argparse
from pathlib import Path


def search_files(root, query):
    root = Path(root)
    if not root.is_dir():
        raise ValueError("Choose an existing directory.")
    if not query.strip():
        raise ValueError("Enter a non-empty search term.")
    return sorted(p.relative_to(root).as_posix() for p in root.rglob("*")
                  if p.is_file() and query.casefold() in p.name.casefold())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory")
    parser.add_argument("query")
    args = parser.parse_args()
    try:
        matches = search_files(args.directory, args.query)
    except ValueError as exc:
        parser.error(str(exc))
    print("\n".join(matches) if matches else "No matching files.")


if __name__ == "__main__":
    main()
