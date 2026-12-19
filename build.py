"""Build deterministic packages exclusively from the reviewed skill and licence."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo
from hashlib import sha256
import re
import json

ROOT = Path(__file__).resolve().parent
VERSION = "4.1.0"


def sources():
    core = (ROOT / "SKILL.md").read_text("utf8")
    paths = sorted(re.findall(r"\| (references/[\w-]+\.md) \|", core))
    if len(set(paths)) != 6 or set(paths) != {p.relative_to(ROOT).as_posix() for p in (ROOT/"references").glob("*.md")}:
        raise ValueError("Check reference manifest")
    refs = {p: (ROOT/p).read_text("utf8") for p in paths}
    if not all("# ApplyRivet " + VERSION in s for s in [core, *refs.values()]):
        raise ValueError("Mixed release versions")
    return core, refs


def standalone(core, refs):
    for path, body in refs.items():
        core = core.replace(path, body.splitlines()[0].split(" – ")[1])
    core = core.replace("reference file the request needs, from the references folder next to this file", "section the request needs below")
    core = core.replace("If a reference file is unavailable", "If a section is unavailable")
    return "\n".join([core, *refs.values()])


def examples(refs):
    data = refs["references/data-formats.md"]
    result = {}
    for name, ext, body in re.findall(r"([\w-]+)\.(json|csv)\n```\w+\n(.*?)\n```", data, re.S):
        if ext == "json":
            body = json.dumps(json.loads(body), indent=2)
        result[name + ".example." + ext] = body + "\n"
    if len(result) != 6:
        raise ValueError("Missing examples")
    return result


def build(dest):
    core, refs = sources()
    licence = (ROOT/"LICENSE").read_text("utf8")
    dest.mkdir(parents=True, exist_ok=True)
    outputs = []
    for kind, files in (("modular", {"SKILL.md": core, **refs}),
                        ("standalone", {"SKILL.md": standalone(core, refs)}),
                        ("templates", examples(refs))):
        path = dest / f"ApplyRivet-{VERSION}-{kind}.zip"
        with ZipFile(path, "w") as z:
            for name, text in sorted({**files, "LICENSE": licence}.items()):
                info = ZipInfo("applyrivet/" + name)
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                z.writestr(info, text.encode("utf8"))
        outputs.append(sha256(path.read_bytes()).hexdigest() + "  " + path.name)
    direct = dest / f"ApplyRivet-{VERSION}-standalone.md"
    direct.write_bytes((standalone(core, refs) + "\n\n## Full licence\n\n" + licence).encode("utf8"))
    outputs.append(sha256(direct.read_bytes()).hexdigest() + "  " + direct.name)
    calculator = dest / f"ApplyRivet-{VERSION}-calculator.html"
    calculator.write_bytes((ROOT/"docs/calculator.html").read_text("utf8").encode("utf8"))
    outputs.append(sha256(calculator.read_bytes()).hexdigest() + "  " + calculator.name)
    (dest/"SHA256SUMS").write_bytes(("\n".join(outputs)+"\n").encode())


if __name__ == "__main__":
    build(ROOT / "dist")
