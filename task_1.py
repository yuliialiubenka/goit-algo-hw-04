"""Recursive file copier that sorts files into folders by extension."""

import argparse
import shutil
from pathlib import Path

DEFAULT_DESTINATION_DIR_NAME = "dist"
NO_EXTENSION_DIR_NAME = "no_extension"
DEFAULT_INDENT = "  "


def build_unique_destination_path(target_path: Path) -> Path:
    """Return a unique file path if a file with the same name already exists."""

    if not target_path.exists():
        return target_path

    suffix = target_path.suffix
    stem = target_path.stem
    counter = 1

    while True:
        candidate = target_path.with_name(f"{stem}_{counter}{suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments for the source and destination directories."""

    parser = argparse.ArgumentParser(
        description=(
            "Recursively copy files from a source directory into a destination "
            "directory grouped by file extension."
        )
    )

    parser.add_argument(
        "source_directory",
        type=Path,
        help="Path to the source directory.",
    )

    parser.add_argument(
        "destination_directory",
        type=Path,
        nargs="?",
        default=Path(DEFAULT_DESTINATION_DIR_NAME),
        help=(
            "Path to the destination directory. Defaults to the dist directory "
            "in the current working directory."
        ),
    )

    return parser.parse_args()


def get_extension_folder_name(file_path: Path) -> str:
    """Return the folder name for a file based on its extension."""

    suffix = file_path.suffix.lower().lstrip(".")

    return suffix if suffix else NO_EXTENSION_DIR_NAME


def ensure_directory(path: Path) -> None:
    """Create a directory if it does not already exist."""

    path.mkdir(parents=True, exist_ok=True)


def copy_files_recursively(
    current_directory: Path, destination_directory: Path
) -> None:
    """Recursively walk through a directory and copy files by extension."""

    destination_resolved = destination_directory.resolve(strict=False)

    try:
        entries = list(current_directory.iterdir())
    except (OSError, PermissionError) as error:
        print(f"{DEFAULT_INDENT}Skipping {current_directory}: {error}")

        return

    for entry in entries:
        try:
            resolved_entry = entry.resolve(strict=False)
            if resolved_entry == destination_resolved:
                continue

            if entry.is_dir():
                copy_files_recursively(entry, destination_directory)
                continue

            if not entry.is_file():
                continue

            extension_directory = destination_directory / get_extension_folder_name(
                entry
            )
            ensure_directory(extension_directory)
            destination_file = build_unique_destination_path(
                extension_directory / entry.name
            )
            shutil.copy2(entry, destination_file)
        except (OSError, PermissionError, shutil.Error) as error:
            print(f"{DEFAULT_INDENT}Failed to process {entry}: {error}")


def validate_source_directory(source_directory: Path) -> Path:
    """Validate the source directory and return its resolved path."""

    resolved_source = source_directory.resolve(strict=False)

    if not resolved_source.exists():
        raise FileNotFoundError(f"Source directory does not exist: {source_directory}")
    if not resolved_source.is_dir():
        raise NotADirectoryError(f"Source path is not a directory: {source_directory}")
    return resolved_source


def main() -> None:
    """Run the recursive file copy process."""

    arguments = parse_arguments()

    try:
        source_directory = validate_source_directory(arguments.source_directory)
        destination_directory = arguments.destination_directory.resolve(strict=False)

        ensure_directory(destination_directory)
        copy_files_recursively(source_directory, destination_directory)
    except (FileNotFoundError, NotADirectoryError, PermissionError) as error:
        print(f"Error: {error}")
    except KeyboardInterrupt:
        print("Interrupted by user.")


if __name__ == "__main__":
    main()
