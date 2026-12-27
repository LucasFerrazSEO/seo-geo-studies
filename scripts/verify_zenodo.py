"""Compare local data files with the MD5 published in each Zenodo record."""
import hashlib
import json
import pathlib
import sys
import time
import urllib.request

RECORDS = {"2026-10-ai-mode-tables": "23130681", "2026-11-sources-ai-cites": "24620182", "2026-11-what-blocks-service-business-websites": "24638359", "2026-11-local-business-google-reputation": "24638361", "2026-09-geo-agencies-ai-readiness": "24639676", "2026-09-law-firms-recommended-by-ai": "24641012", "2026-11-ai-visibility-local-services": "24641102", "2026-12-sources-same-question": "25693725"}
ROOT = pathlib.Path(__file__).resolve().parent.parent / "studies"


def published(record, attempts=4):
    """Return {file name: checksum}. Zenodo is often slow, so failed requests are repeated."""
    request = urllib.request.Request(f"https://zenodo.org/api/records/{record}", headers={"User-Agent": "verify-zenodo/1.0"})
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return {f["key"]: f["checksum"] for f in json.load(response)["files"]}
        except (OSError, ValueError) as error:
            if attempt == attempts:
                sys.exit(f"Zenodo did not answer for record {record}: {error}")
            time.sleep(5 * attempt)


bad = 0
for folder, record in RECORDS.items():
    files = published(record)
    for path in sorted((ROOT / folder / "data").iterdir()):
        if path.name not in files:
            print("--  ", folder, path.name, "(not in the Zenodo record)")
            continue
        ok = files.get(path.name) == "md5:" + hashlib.md5(path.read_bytes()).hexdigest()
        bad += not ok
        print("ok  " if ok else "FAIL", folder, path.name)
sys.exit(1 if bad else 0)
