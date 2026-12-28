import json, os, sys
quiet = "-q" in sys.argv
src = os.environ.get("VCF_PATH", "contacts.vcf")
seen = set()
with open(src, encoding="utf-8") as fh:
    for raw in fh:
        if raw.startswith("EMAIL:"):
            val = raw.split(":", 1)[1].strip().lower()
            if val not in seen:
                seen.add(val)
                if not quiet: print(json.dumps({"email": val}))