"""Bài 13 (IJCARS): fill {{key}} placeholders and [@key] citations in *_src.md from results/*.json and refs.json.
Citations are numbered by first appearance (Springer numbered style, square brackets). Every number in the text comes from
results/*.json via this script; nothing is typed by hand. A key whose source file does not exist yet stays null in values.json and is
printed as [[key]] in the *_filled.md files, so missing values are visible.

Sources (exist now): split_counts, data_gate, nlst501_counts, eval_<ver>_s0 (per version), offset_robustness.
Sources (expected, written by later scripts; schema fixed here so those scripts can follow it):
  analysis_primary.json       src/analyze.py (structure as in that script)
  secondary2.json             {"cpm_ci": {"<ver>": {"lidc_test": [lo, hi]}}, "ensemble": {"lidc_test": {"cpm": x, "diff_vs_best": x, "ci": [lo, hi], "best": "<ver>"}}}
  descriptive.json            {"<ver>": {"params": n, "gflops": x, "sec_per_scan": x}}
  end_to_end.json             {"n_cancer": n, "n_benign": n, "miss_best": x, "miss_ens": x, "auc_a": x, "auc_b": x, "dauc": x, "dauc_ci": [lo, hi]}
  seeds.json                  {"n_versions_3seeds": n, "or_lidc_merged": x, "or_lidc_merged_ci": [lo, hi]}
  status.json                 {"mamba_yolo": "<one sentence>"}
usage: python3 manuscript/fill_values.py"""
import json, re, os
H = os.path.dirname(os.path.abspath(__file__)); R = f"{H}/../results"
def J(name):
    p = f"{R}/{name}.json"
    return json.load(open(p)) if os.path.exists(p) else None
REFS = json.load(open(f"{H}/refs.json"))
VERS = ["v5n", "v6n", "v8n", "v9t", "v10n", "11n", "12n", "26n"]
SLUG = {"v5n": "v5", "v6n": "v6", "v8n": "v8", "v9t": "v9", "v10n": "v10", "11n": "v11", "12n": "v12", "26n": "v26"}
NAME = {"v5n": "YOLOv5n", "v6n": "YOLOv6n", "v8n": "YOLOv8n", "v9t": "YOLOv9t", "v10n": "YOLOv10n", "11n": "YOLO11n", "12n": "YOLO12n", "26n": "YOLO26n"}
def mn(x): return str(x).replace("-", "−")
def f2(x): return mn(f"{x:.2f}")
def f3(x): return mn(f"{x:.3f}")
def s3(x): return "0.000" if abs(x) < 0.0005 else mn(f"{x:+.3f}").replace("+", "")
def ci2(c): return f"{f2(c[0])}–{f2(c[1])}"
def ci3s(c): return f"{s3(c[0])} to {s3(c[1])}"
def P(p): return "<0.001" if p < 0.001 else (f"{p:.3f}" if p < 0.1 else f"{p:.2f}")
def pc(x): return f"{100 * x:.1f}%"
def n_(x): return f"{x:,}"

V = {}
# ---- data (exists)
DG, SC, NC = J("data_gate"), J("split_counts"), J("nlst501_counts")
V.update(n_scans_all=n_(DG["lidc_scans_thk_le2.5"]), n_ref_all=n_(DG["luna16_style_nodules"]), n_scans_nod=DG["scans_with_nodule"])
for sp, k in (("train", "tr"), ("val", "va"), ("test", "te")):
    s = SC[sp]; bt = s["by_type"]
    V.update({f"{k}_scans": s["scans"], f"{k}_ref": s["ref_nodules"], f"{k}_solid": bt.get("solid", 0), f"{k}_ps": bt.get("partsolid", 0),
              f"{k}_ns": bt.get("nonsolid", 0), f"{k}_sub": bt.get("partsolid", 0) + bt.get("nonsolid", 0)})
assert sum(SC[s]["scans"] for s in SC) == DG["lidc_scans_thk_le2.5"] and sum(SC[s]["ref_nodules"] for s in SC) == DG["luna16_style_nodules"]
bt = NC["ref_by_type"]
V.update(nl_series=NC["series"], nl_part=NC["participants"], nl_ref=n_(NC["reference_nodules"]), nl_solid=bt["solid"], nl_ps=bt["partsolid"],
         nl_ns=bt["nonsolid"], nl_sub=bt["partsolid"] + bt["nonsolid"], nl_unk=n_(bt["unknown"]), nl_unk_pct=pc(bt["unknown"] / NC["reference_nodules"]),
         nl_thk=f"{NC['thickness_median']:.1f}")
# ---- per-version detection (eval_<ver>_s0.json; exists for the versions already run)
EV = {v: J(f"eval_{v}_s0") for v in VERS}
for v in VERS:
    k = SLUG[v]; e = EV[v]
    for st, sk in (("lidc_test", "te"), ("nlst501", "nl")):
        d = e.get(st) if e else None
        V[f"{k}_cpm_{sk}"] = f3(d["cpm"]) if d else None
        V[f"{k}_sens_{sk}"] = f2(d["sens_at_op"]) if d else None
        V[f"{k}_fp_{sk}"] = f2(d["fp_per_scan_at_op"]) if d else None
ALL = all(EV[v] and "lidc_test" in EV[v] and "nlst501" in EV[v] for v in VERS)  # ranges only once all 8 versions exist
for st, sk in (("lidc_test", "te"), ("nlst501", "nl")):
    for q, key in (("cpm", "cpm"), ("sens_at_op", "sens"), ("fp_per_scan_at_op", "fp")):
        xs = [EV[v][st][q] for v in VERS] if ALL else None
        fm = f3 if q == "cpm" else f2
        V[f"{key}_min_{sk}"] = fm(min(xs)) if xs else None; V[f"{key}_max_{sk}"] = fm(max(xs)) if xs else None
# ---- primary + secondary 1/2 (analysis_primary.json)
AP = J("analysis_primary")
for st, sk in (("lidc_test", "te"), ("nlst501", "nl")):
    a = AP[st] if AP else None
    if a:
        js = list(a["jaccard"].values()); po = a["primary_or_subsolid"]; ct = a["core_by_type"]
        V.update({f"pj_mean_{sk}": f2(a["jaccard_mean"]), f"pj_min_{sk}": f2(min(js)), f"pj_max_{sk}": f2(max(js)),
                  f"miss8_{sk}": a["miss_count_hist"]["8"], f"core_{sk}": a["core_misses"], f"core_pct_{sk}": pc(a["core_misses"] / a["n_nodules"]),
                  f"core_sub_{sk}": ct.get("partsolid", 0) + ct.get("nonsolid", 0), f"core_sol_{sk}": ct.get("solid", 0),
                  f"or_{sk}": f2(po["OR"]) if "OR" in po else None, f"orci_{sk}": ci2(po["ci"]) if "ci" in po else None, f"orp_{sk}": P(po["p"]) if "p" in po else None})
        ss = a["sens_subsolid_minus_solid"]; ds = [ss[v]["diff"] for v in VERS]
        V.update({f"dsub_min_{sk}": s3(min(ds)), f"dsub_max_{sk}": s3(max(ds)), f"n_sig_{sk}": sum(ss[v]["p_holm"] < 0.05 for v in VERS)})
        sp_ = list(a["spearman_scores"].values()); V.update({f"sp_min_{sk}": f2(min(sp_)), f"sp_max_{sk}": f2(max(sp_))})
        if sk == "te":
            sb = a["sens_by_size_type"]
            def mean_bin(t):
                xs = [sb[v][f"6-<10|{t}"][0] for v in VERS if sb[v][f"6-<10|{t}"][0] is not None]; return f2(sum(xs) / len(xs)) if xs else None
            V["szb_sol_te"] = mean_bin("solid")
            sub = [(sb[v]["6-<10|partsolid"], sb[v]["6-<10|nonsolid"]) for v in VERS]
            xs = [((p[0] or 0) * p[1] + (q[0] or 0) * q[1]) / (p[1] + q[1]) for p, q in sub if p[1] + q[1] > 0]
            V["szb_sub_te"] = f2(sum(xs) / len(xs)) if xs else None
    else:
        for x in ("pj_mean", "pj_min", "pj_max", "miss8", "core", "core_pct", "core_sub", "core_sol", "or", "orci", "orp", "dsub_min", "dsub_max", "n_sig", "sp_min", "sp_max"):
            V[f"{x}_{sk}"] = None
        if sk == "te": V["szb_sol_te"] = V["szb_sub_te"] = None
V["primary_verdict"] = ("supported" if AP["primary_claim"] else "not supported") if AP else None
# ---- secondary 2 (CPM CIs, ensemble), descriptive, end-to-end, seeds, status
S2, DS, E2, SD, ST = J("secondary2"), J("descriptive"), J("end_to_end"), J("seeds"), J("status")
for v in VERS:
    k = SLUG[v]
    V[f"{k}_cpmci_te"] = ci2(S2["cpm_ci"][v]["lidc_test"]) if S2 else None
    V[f"{k}_par"] = f"{DS[v]['params'] / 1e6:.1f}" if DS else None
en = S2["ensemble"]["lidc_test"] if S2 else None
enl = S2["ensemble"]["nlst501"] if S2 else None
V.update(ens_cpm_nl=f3(enl["cpm"]) if enl else None, ens_d_nl=s3(enl["diff_vs_best"]) if enl else None, ens_dci_nl=ci3s(enl["ci"]) if enl else None)
V.update(ens_cpm_te=f3(en["cpm"]) if en else None, ens_d_te=s3(en["diff_vs_best"]) if en else None, ens_dci_te=ci3s(en["ci"]) if en else None,
         best_ver=NAME[en["best"]] if en else None)
V.update(par_min=f"{min(DS[v]['params'] for v in VERS) / 1e6:.1f}" if DS else None, par_max=f"{max(DS[v]['params'] for v in VERS) / 1e6:.1f}" if DS else None,
         gf_min=f"{min(DS[v]['gflops'] for v in VERS):.1f}" if DS else None, gf_max=f"{max(DS[v]['gflops'] for v in VERS):.1f}" if DS else None,
         time_min=f"{min(DS[v]['sec_per_scan'] for v in VERS):.0f}" if DS and all(DS[v].get('sec_per_scan') is not None for v in VERS) else None,
         time_max=f"{max(DS[v]['sec_per_scan'] for v in VERS):.0f}" if DS and all(DS[v].get('sec_per_scan') is not None for v in VERS) else None)
V.update(e2e_nc=E2["n_cancer"] if E2 else None, e2e_nb=n_(E2["n_benign"]) if E2 else None, e2e_miss_best=pc(E2["miss_best"]) if E2 else None,
         e2e_miss_ens=pc(E2["miss_ens"]) if E2 else None, e2e_auc_a=f2(E2["auc_a"]) if E2 else None, e2e_auc_b=f2(E2["auc_b"]) if E2 else None,
         e2e_d=s3(E2["dauc"]) if E2 else None, e2e_dci=ci3s(E2["dauc_ci"]) if E2 else None)
V.update(seed_nver=SD["n_versions_3seeds"] if SD else None, seed_or_te=f"{f2(SD['or_lidc_merged'])} (95% CI {ci2(SD['or_lidc_merged_ci'])})" if SD else None)
V["mamba_status"] = ST["mamba_yolo"] if ST and "mamba_yolo" in ST else None
# ---- secondary 4: offset robustness (exists)
OF = J("offset_robustness")
A_ = OF["strata"]["all"]; br = A_["by_radius"]
V.update(off_n=n_(A_["n"]), off_mal=A_["malignant"], off_auc0=f2(br["0"]["auc_mean_dir"]), off_auc8=f2(br["8"]["auc_mean_dir"]), off_w8=f2(br["8"]["auc_worst_dir"]))
for r in ("2", "4", "6", "8"): V[f"off_d{r}"] = s3(br[r]["dauc_mean_dir"])
V["off_loss4"] = f3(max(0.0, -br["2"]["dauc_mean_dir"], -br["4"]["dauc_mean_dir"]))
OC = J("offset_ci")  # src/offset_ci.py: CI of the mean-over-directions dAUC
V["off_dci8"] = ci3s(OC["strata"]["all"]["by_radius"]["8"]["dauc_mean_dir_ci"]) if OC else None
V["off_dci4"] = ci3s(OC["strata"]["all"]["by_radius"]["4"]["dauc_mean_dir_ci"]) if OC else None
V["off_dm8"] = s3(br["8"]["auc_of_mean_score"] - br["0"]["auc_of_mean_score"]); V["off_dmci8"] = ci3s(br["8"]["dauc_ci_meanscore"])
for t, k in (("solid", "sol"), ("subsolid", "sub")):
    s = OF["strata"][t]; V.update({f"off_n_{k}": s["n"], f"off_mal_{k}": s["malignant"], f"off_{k}_d8": s3(s["by_radius"]["8"]["dauc_mean_dir"])})

# post hoc analyses (results/posthoc_overlap.json, src/posthoc_overlap.py)
PH = J("posthoc_overlap")
OFS = OF["strata"]; V["off_n_unk"] = OFS["all"]["n"] - OFS["solid"]["n"] - OFS["subsolid"]["n"]
if PH:
    for s_, k in (("lidc_test", "te"), ("nlst501", "nl")):
        r = PH[s_]; pdo = r["pooled_detection_or_subsolid"]; cr = r["core_rule_sensitivity"]; fp = list(r["fp_per_scan_at_op"].values())
        V.update({f"kap_{k}": f2(r["kappa_mean"]), f"kapr_{k}": ci2(r["kappa_range"]), f"jind_{k}": f2(r["jaccard_indep_mean"]),
                  f"pool_{k}": f2(pdo["OR"]), f"poolci_{k}": ci2(pdo["ci"]), f"poolp_{k}": P(pdo["p"]),
                  f"c5_{k}": f2(cr[">=5 of 8"]["OR"]), f"c7_{k}": f2(cr[">=7 of 8"]["OR"])})
        if k == "nl": V.update(fp_min_nl=f2(min(fp)), fp_max_nl=f2(max(fp)))
SO = J("seed_overlap")
if SO and SD:
    for s_, k in (("lidc_test", "te"), ("nlst501", "nl")):
        w = SO[s_]["within_version_between_seed"]; b = SO[s_]["between_version_same_seed"]
        V.update({f"sw_j_{k}": f2(w["jaccard_mean"]), f"sw_k_{k}": f2(w["kappa_mean"]), f"bv_j_{k}": f2(b["jaccard_mean"]), f"bv_k_{k}": f2(b["kappa_mean"])})
    mc = [r["cpm_lidc_merged"] for r in SD["per_version"].values()]
    CD = PH['core_description']; pc = lambda x: f"{100 * x:.1f}%"
    V.update(cm_d_te=CD['lidc_test']['core']['diam_q'][1], ot_d_te=CD['lidc_test']['other']['diam_q'][1], cm_d_nl=CD['nlst501']['core']['diam_q'][1], ot_d_nl=CD['nlst501']['other']['diam_q'][1], cr_un_nl=pc(CD['nlst501']['unknown_type']['core_rate']), cr_kn_nl=pc(CD['nlst501']['known_type']['core_rate']))
    V.update(sm_min=f3(min(mc)), sm_max=f3(max(mc)), seed_or_nl=f"{f2(SD['or_nlst_merged'])} (95% CI {ci2(SD['or_nlst_merged_ci'])})", stg_nl=PH['core_miss_stage']['nlst501']['core_with_candidate_below_threshold'])
V["word_total"] = None
cited = []
def cite(m):
    out = []
    for k in [x.strip().lstrip("@") for x in m.group(1).split(";")]:
        assert k in REFS, k
        if k not in cited: cited.append(k)
        out.append(cited.index(k) + 1)
    out = sorted(set(out)); s = []; i = 0
    while i < len(out):
        j = i
        while j + 1 < len(out) and out[j + 1] == out[j] + 1: j += 1
        s.append(f"{out[i]}-{out[j]}" if j - i >= 2 else ", ".join(str(x) for x in out[i:j + 1])); i = j + 1
    return "[" + ", ".join(s) + "]"
KEYS = set()
def fill(src, dst, refs=False):
    t = open(f"{H}/{src}").read(); ks = set(re.findall(r"\{\{(\w+)\}\}", t)); KEYS.update(ks)
    unk = sorted(ks - set(V)); assert not unk, (src, "placeholders without a rule in fill_values.py:", unk)
    t = re.sub(r"\{\{(\w+)\}\}", lambda m: str(V[m.group(1)]) if V[m.group(1)] is not None else f"[[{m.group(1)}]]", t)
    t = re.sub(r"\[(@[^\]]+)\]", cite, t)
    if refs: t = t.replace("<!--REFLIST-->", "\n\n".join(f"{i + 1}. {REFS[k]}" for i, k in enumerate(cited)))
    open(f"{H}/{dst}", "w").write(t); return t
def words(t):
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.S); t = re.sub(r"^\|[\s:|-]+\|$", " ", t, flags=re.M)
    return len(re.findall(r"[^\s|#*]+", t.replace("|", " ")))
if __name__ == "__main__":
    ms = fill("manuscript_src.md", "manuscript_filled.md", refs=True)
    tp = fill("title_page_src.md", "title_page_filled.md") if os.path.exists(f"{H}/title_page_src.md") else ""
    if os.path.exists(f"{H}/cover_letter_src.md"): fill("cover_letter_src.md", "cover_letter_filled.md")
    body, _, refl = ms.partition("<!--REFERENCES-->"); main, _, rest = body.partition("<!--TABLES-->")
    ab = main.split("## Abstract")[1].split("**Keywords")[0]
    tpa = tp.split("## Word count")[0] if tp else ""
    wc = dict(abstract=words(ab), main_incl_title_abstract_declarations=words(main), tables_algorithm_captions=words(rest), references=words(refl),
              title_page_authors=words(tpa.split("## Authors")[1]) if "## Authors" in tpa else 0)
    wc["total"] = sum(v for k, v in wc.items() if k != "abstract"); V["word_total"] = n_(wc["total"])
    if tp: fill("title_page_src.md", "title_page_filled.md")  # second pass with the word count
    if os.path.exists(f"{H}/cover_letter_src.md"): fill("cover_letter_src.md", "cover_letter_filled.md")
    out = {k: V.get(k) for k in sorted(KEYS)}
    json.dump(out, open(f"{H}/values.json", "w"), indent=1, ensure_ascii=False)
    print("word counts", wc); print("refs cited", len(cited), "unused", [k for k in REFS if k not in cited])
    print("null placeholders", len([k for k in out if out[k] is None]), "of", len(out)); print(sorted(k for k in out if out[k] is None))
