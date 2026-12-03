"""Build the upload bundle from the portable runtime files."""
import argparse
import io
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "seed-synthesis"


def package_bytes():
    """Use fixed archive metadata and an ordered list of runtime files."""
    names = ["SKILL.md", "LICENSE.txt"]
    for folder in ("references", "templates"):
        names.extend(
            f"{folder}/{path.name}" for path in sorted((SKILL / folder).glob("*.md"))
        )

    stream = io.BytesIO()
    with ZipFile(stream, "w", compression=ZIP_STORED) as archive:
        for name in names:
            # Normalize Git's platform line endings before creating the ZIP.
            data = (SKILL / name).read_text(encoding="utf-8").encode("utf-8")
            archive.writestr(ZipInfo(name), data)
    return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Path to a new .zip file")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".zip":
        parser.error("output must end in .zip")
    try:
        data = package_bytes()
        with args.output.open("xb") as output:
            output.write(data)
    except OSError as error:
        parser.exit(1, f"{error}\n")
    print(args.output)


if __name__ == "__main__":
    main()
