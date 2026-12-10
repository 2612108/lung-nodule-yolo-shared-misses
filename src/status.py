"""Bài 13: status record for protocol items that are decisions, not measurements (results/status.json).
Protocol v1 section 3: Mamba-YOLO (separate AGPL-3.0 repo) is added only if it builds and trains on the 12-GB GPU within 1 day with the
same recipe; otherwise it is dropped and reported (no substitute chosen on results). The manuscript sentence is taken from
"mamba_yolo" verbatim (fill_values.py key mamba_status); it stays null until the attempt has been made and logged.
usage: venv/bin/python src/status.py                      -> refresh auto fields, keep the recorded sentence
       venv/bin/python src/status.py mamba "<sentence>"   -> record the outcome sentence (with today's date in the log)"""
import os, sys, json, glob, datetime
H = os.path.expanduser("~/paper13"); F = f"{H}/results/status.json"
S = json.load(open(F)) if os.path.exists(F) else dict(mamba_yolo=None, log=[])
S["auto"] = dict(mamba_runs_found=sorted(os.path.basename(p) for p in glob.glob(f"{H}/runs/*mamba*")),
                 checked=datetime.date.today().isoformat())
if len(sys.argv) >= 3 and sys.argv[1] == "mamba":
    S["mamba_yolo"] = sys.argv[2]; S["log"].append(dict(date=datetime.date.today().isoformat(), mamba_yolo=sys.argv[2]))
S["notes"] = ["As of the last check, no Mamba-YOLO run exists in runs/ and none is queued in run_queue2.sh (seed-0 queue: 8 ultralytics versions)."
              if not S["auto"]["mamba_runs_found"] else "Mamba-YOLO run directories found; record the outcome with 'status.py mamba'."]
json.dump(S, open(F, "w"), indent=1); print(json.dumps(S, indent=1))
