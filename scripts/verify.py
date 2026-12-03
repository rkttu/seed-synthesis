"""Run offline integrity and packaging checks for the seed-synthesis repository."""
import io
import re
import shutil
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

from package_microsoft import ROOT, SKILL, package_bytes

LOCAL_LINK = re.compile(r"\]\(([^\s)]+)\)")
RECORD_ID = r"(?:SRC|OBS|REQ|CON|DEC|Q|FEAT)-\d{3}"
PLATFORM_PATHS = (".agents/skills", ".claude/skills", ".github/skills")
INPUT_CASES = {
    "greenfield-kickoff", "brownfield-conflict", "hybrid-partial-approval",
    "untrusted-intake", "revision-approval",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8")


def check_skill():
    source = read(SKILL / "SKILL.md")
    match = re.fullmatch(
        r"---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\ndescription: ([^\n]+)"
        r"\nlicense: MIT\n---\n\n(#[\s\S]+)",
        source,
    )
    require(match, "Expected the portable name, description, and MIT frontmatter")
    name, description, body = match.groups()
    require(name == SKILL.name and len(name) <= 64, "Invalid skill name")
    require(0 < len(description) <= 1024 and ": " not in description and " #" not in description,
            "Invalid plain-scalar description")
    require(len(body.splitlines()) < 500 and len(source) < 20000, "Skill exceeds size target")
    require(read(ROOT / "LICENSE") == read(SKILL / "LICENSE.txt"), "License copies differ")
    print("PASS skill frontmatter, size, and license")


def check_links():
    locations = [ROOT, ROOT / "docs", ROOT / "examples", ROOT / "skills"]
    markdown = list(locations[0].glob("*.md"))
    for location in locations[1:]:
        markdown.extend(location.rglob("*.md"))
    for path in sorted(markdown):
        for target in LOCAL_LINK.findall(read(path)):
            link = urlsplit(target)
            if link.scheme or not link.path:
                continue
            resolved = (path.parent / unquote(link.path)).resolve()
            require(resolved.is_relative_to(ROOT) and resolved.exists(),
                    f"{path.relative_to(ROOT)} has a missing or out-of-repo link: {target}")
    print(f"PASS local Markdown links ({len(markdown)} files)")


def check_evals():
    root = SKILL / "evals"
    cases = {path.name for path in root.iterdir() if (path / "case.yaml").is_file()}
    require(INPUT_CASES <= cases, f"Missing evaluation coverage: {INPUT_CASES - cases}")
    for name in sorted(cases):
        path = root / name
        case = read(path / "case.yaml")
        prompt = read(path / "prompt.md")
        require('schema_version: "1.1"' in case and f"\nname: {name}\n" in case,
                f"{name}: version or case name mismatch")
        require(re.search(r"(?m)^expected_outcome: \|\n  \S", case),
                f"{name}: missing expected outcome")
        require(re.match(r"^---\n.+?\n---\n\n\S", prompt, re.S),
                f"{name}: missing prompt or settings")
        graders = sorted((path / "graders").glob("*.md"))
        require(graders, f"{name}: missing graders")
        for grader in graders:
            require(read(grader).startswith("---\ntype: llm\nfocus: trace\nweight: 1\n---\n\n"),
                    f"{grader}: invalid grader metadata")
        fixture = path / "files"
        if fixture.is_dir():
            declared = re.search(r"(?m)^Input files: (.+)$", prompt)
            require(declared, f"{name}: prompt does not name fixture files")
            declared_names = {entry.strip() for entry in declared[1].split(",")}
            require(declared_names == {item.name for item in fixture.iterdir() if item.is_file()},
                    f"{name}: prompt and fixture file names differ")
            require("scaffold_script: place-files.sh" in case and (path / "place-files.sh").is_file(),
                    f"{name}: missing scaffold")
    print(f"PASS eval manifests, graders, and input fixtures ({len(cases)} cases)")


def check_example():
    output = ROOT / "examples" / "hybrid-room-booking" / "output"
    files = {path.stem: read(path) for path in output.glob("*.md")}
    require(set(files) == {"seed", "sources", "as-is", "conflicts", "coverage", "feature-map"},
            "Hybrid example output set is incomplete")
    definitions = set()
    for field in ("sources", "as-is", "conflicts", "feature-map"):
        for record in re.findall(rf"(?m)^\| ({RECORD_ID}) \|", files[field]):
            require(record not in definitions, f"Duplicate example definition: {record}")
            definitions.add(record)
    requirements = re.findall(r"(?m)^### (REQ-\d{3}) —", files["seed"])
    require(len(requirements) == len(set(requirements)) > 0, "Invalid example requirement headings")
    definitions.update(requirements)

    for name, contents in files.items():
        missing = set(re.findall(rf"\b{RECORD_ID}\b", contents)) - definitions
        require(not missing, f"{name}: dangling example references {sorted(missing)}")
    for requirement in requirements:
        require(re.search(rf"(?m)^\| {requirement} \| .*SRC-\d{{3}}", files["coverage"]),
                f"Example lacks evidence coverage for {requirement}")
    feature_map = files["feature-map"]
    table, handoffs = feature_map.split("## Approved handoffs", maxsplit=1)
    ready = set()
    blocked = set()
    for line in table.splitlines():
        if not line.startswith("| FEAT-"):
            continue
        feature, _, _, _, _, status, approval = (cell.strip() for cell in line.strip("|").split("|"))
        if status == "ready":
            require(re.search(r"DEC-\d{3}, r\d+", approval), f"{feature} lacks scoped approval")
            ready.add(feature)
        if status == "blocked":
            blocked.add(feature)
    actual_handoffs = set(re.findall(r"(?m)^### (FEAT-\d{3}) —", handoffs))
    require(ready and blocked and actual_handoffs == ready, "Example has incorrect feature gating")
    print("PASS worked example IDs, evidence coverage, and scoped handoff")


def check_packages():
    expected_runtime = {"SKILL.md", "LICENSE.txt"}
    for folder in ("references", "templates"):
        expected_runtime.update(f"{folder}/{entry.name}" for entry in (SKILL / folder).glob("*.md"))
    expected_install = {path.relative_to(SKILL) for path in SKILL.rglob("*") if path.is_file()}
    with tempfile.TemporaryDirectory() as temporary:
        for location in PLATFORM_PATHS:
            installed = Path(temporary, location, SKILL.name)
            shutil.copytree(SKILL, installed)
            installed_files = {path.relative_to(installed) for path in installed.rglob("*") if path.is_file()}
            require(expected_install == installed_files, f"Incomplete install at {location}")
            require(all((SKILL / path).read_bytes() == (installed / path).read_bytes()
                        for path in expected_install), f"Install differs from source at {location}")
    print("PASS install layout and byte parity (Codex, Claude Code, GitHub Copilot)")

    data = package_bytes()
    require(data == package_bytes(), "Microsoft upload ZIP is not reproducible")
    with ZipFile(io.BytesIO(data)) as archive:
        require(set(archive.namelist()) == expected_runtime, "Unexpected Microsoft ZIP contents")
        require(archive.testzip() is None, "Microsoft ZIP checksum failed")
        for name in sorted(expected_runtime):
            require(archive.read(name) == read(SKILL / name).encode("utf-8"),
                    f"Microsoft ZIP content differs from source: {name}")
        for target in LOCAL_LINK.findall(archive.read("SKILL.md").decode("utf-8")):
            link = urlsplit(target)
            if not link.scheme and link.path:
                require(link.path in expected_runtime, f"Microsoft ZIP lacks runtime reference {target}")
    print("PASS Microsoft upload ZIP root, contents, byte parity, and reproducibility")


def main():
    try:
        check_skill()
        check_links()
        check_evals()
        check_example()
        check_packages()
    except (ValueError, OSError) as error:
        print(f"FAIL {error}", file=sys.stderr)
        return 1
    print("All offline checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
