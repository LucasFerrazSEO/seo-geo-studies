"""Check the checksums of every study and the relative links of every README."""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []
studies = sorted(p for p in (ROOT / "studies").iterdir() if p.is_dir())
for study in studies:
    listed = set()
    for line in (study / "checksums.sha256").read_text(encoding="utf-8").splitlines():
        digest, name = line.split(maxsplit=1)
        name = name.lstrip("*")
        listed.add(name)
        path = study / name
        if not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            errors.append("%s: checksum of %s" % (study.name, name))
    for path in (study / "data").iterdir():
        if "data/" + path.name not in listed:
            errors.append("%s: %s is not in checksums.sha256" % (study.name, path.name))
for page in list(ROOT.glob("*.md")) + list(ROOT.glob("studies/*/README*.md")):
    for target in re.findall(r"\]\(([^)#\s]+)", page.read_text(encoding="utf-8")):
        if "://" not in target and not target.startswith("mailto:") and not (page.parent / target).exists():
            errors.append("%s: broken link %s" % (page.relative_to(ROOT).as_posix(), target))
for name in ("README.md", "README.pt-BR.md", "README.es.md"):
    text = (ROOT / name).read_text(encoding="utf-8")
    for study in studies:
        if "studies/%s/" % study.name not in text:
            errors.append("%s: missing study %s" % (name, study.name))
print("\n".join(errors) or "ok: %d studies" % len(studies))
sys.exit(1 if errors else 0)
