import os
import sys

# fixed entry text
TEXT = "I count the cracks in my soil while you water the new fern on the other shelf."

# default output dir
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# create dir if needed
os.makedirs(out_dir, exist_ok=True)

# build exact content
content = TEXT + "\n"

# validate length and non-whitespace
if not (1 <= len(content) <= 160 and content.strip()):
    raise ValueError("entry content invalid")

# write primary entry
primary = os.path.join(out_dir, "entry" + os.extsep + "txt")
with open(primary, "w", encoding="utf-8") as f:
    f.write(content)

# best-effort copy to /output when different
if os.path.abspath(out_dir) != "/output":
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(content)
    except Exception:
        pass

# report
print(primary)
print(len(content))