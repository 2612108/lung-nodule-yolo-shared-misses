"""Anonymized code + protocol archive for double-blind review (Online Resource): tracked files of src/, protocol/, results/*.json
(aggregate only) and manuscript build scripts; author-free commit log (hash, ISO date, subject). Identity strings are checked.
-> manuscript/out/Code_and_protocol_anonymized.zip"""
import os, subprocess, zipfile, re
H = os.path.expanduser("~/paper13"); os.chdir(H)
files = subprocess.check_output(["git", "ls-files"], text=True).split()
keep = [f for f in files if f != "src/make_code_archive.py" and f.startswith(("src/", "protocol/")) or (f.startswith("results/") and f.endswith(".json"))
        or (f.startswith("manuscript/") and f.endswith(".py") and "make_refs" not in f)]
log = subprocess.check_output(["git", "log", "--date=iso", "--format=%h  %ad  %s"], text=True)
BAD = re.compile(r"2612108|\bLai\b|Nguyen|Tuyen|Nghia|hcmute|bitthui|Claude-Session|ORCID", re.I)
def redact(t):  # blinding: no project numbering, prior submissions, local site names or absolute data paths
    t = re.sub(r"/media/\w+/\w+", "<data>", t); t = re.sub(r"~/(paper\w*|lung-nodule-ai-8001|nlst)\b", "<project>", t)
    t = re.sub(r"(?i)b\u00e0i\s*\d+", "this study", t); t = re.sub(r"(?i)\bpaper[- _]?\d+\b", "a previous study by the authors", t)
    t = re.sub(r"\bBVUB\b", "a local hospital", t); t = re.sub(r"(?i)mock (review|r\d)", "internal review", t); return t
out = f"{H}/manuscript/out/Code_and_protocol_anonymized.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in keep:
        t = open(f, encoding="utf-8", errors="ignore").read().replace(os.path.expanduser("~"), "~").replace("Quang-Tuyen Lai", "[author]")
        t = redact(t)
        hits = BAD.findall(t); assert not hits, (f, hits[:3])
        z.writestr(f"code/{f}", t)
    assert not BAD.findall(log), BAD.findall(log)[:3]
    z.writestr("code/COMMIT_LOG.txt", "Commit history of the private repository (hash, date with time zone, subject). Author fields removed; project names in subjects redacted for blinding.\n\n" + redact(log))
    z.writestr("code/README.txt", "Analysis code, protocol (protocol/ folder, with dated amendments 1-2) and aggregate result files.\n"
               "No images, identifiers, per-participant tables or weights are included. Paths are relative to the user home (~).\n")
print("wrote", out, len(keep), "files")
