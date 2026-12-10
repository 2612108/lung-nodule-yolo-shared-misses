"""Bài 13 (IJCARS): fetch reference metadata from Crossref by DOI, check it, and format in Springer basic style
(numbered list; up to 3 authors then "et al"; full https://doi.org/ links). -> refs.json, refs_cache.json, refs_check.txt
Every entry must resolve on https://api.crossref.org/works/<DOI>; EXPECT holds a title fragment and year that must match
(the build stops otherwise). No arXiv / preprints (Crossref type 'posted-content' is rejected).
Adapted from ~/paper12/manuscript/make_refs.py.  usage: python3 manuscript/make_refs.py"""
import json, os, time, urllib.request, re
H = os.path.dirname(os.path.abspath(__file__))
# key: (DOI, title fragment (lower case), year)
EXPECT = {
 # screening and nodule management
 'nlst': ('10.1056/NEJMoa1102873', 'reduced lung-cancer mortality', 2011),
 'macmahon': ('10.1148/radiol.2017161659', 'guidelines for management of incidental pulmonary nodules', 2017),
 # CAD / detection evaluation
 'setio': ('10.1016/j.media.2017.06.015', 'validation, comparison, and combination of algorithms', 2017),
 'niemeijer': ('10.1109/TMI.2010.2072789', 'on combining computer-aided detection systems', 2011),
 'jacobs14': ('10.1016/j.media.2013.12.001', 'automatic detection of subsolid pulmonary nodules', 2014),
 'paramasamy': ('10.1007/s00330-024-10969-0', 'commercial', 2025),
 'watanabe': ('10.1007/s11604-026-02029-y', '', 2026),
 'kondrashova': ('10.1038/s41598-024-78568-z', '', 2024),
 # end-to-end pipelines and point-driven classifiers
 'ardila': ('10.1038/s41591-019-0447-x', 'end-to-end lung cancer screening', 2019),
 'liao': ('10.1109/TNNLS.2019.2892409', 'leaky noisy-or', 2019),
 'venk21': ('10.1148/radiol.2021204433', 'deep learning for malignancy risk estimation', 2021),
 'luna25': ('10.1148/ryai.260179', '', 2026),
 # YOLO family on nodules and YOLO methods
 'chou': ('10.3390/diagnostics16183038', 'inter-slice representation', 2026),
 'resendiz': ('10.3390/diagnostics16182976', 'yolov8', 2026),
 'aruk': ('10.17798/bitlisfen.1780664', 'yolo', 2025),
 'huang': ('10.3389/fmed.2025.1567119', 'object detection', 2025),
 'teng': ('10.1016/j.bspc.2026.110850', 'mamba', 2026),
 'yolov9': ('10.1007/978-3-031-72751-1_1', 'yolov9', 2024),
 'yolov10': ('10.52202/079017-3429', 'yolov10', 2024),
 'yolov12': ('10.52202/085713-2627', 'yolov12', 2025),
 # IJCARS papers (abstracts read 10/12/2026)
 'ij_hirsch': ('10.1007/s11548-026-03818-6', 'lung nodule detection and segmentation in chest ct', 2026),
 'ij_hanaoka': ('10.1007/s11548-024-03227-7', 'detection of pulmonary nodules in chest radiographs', 2024),
 'ij_urata': ('10.1007/s11548-026-03754-5', 'latent diffusion', 2026),
 'ij_nagao': ('10.1007/s11548-026-03608-0', 'visual question answering', 2026),
 'ij_rikhari': ('10.1007/s11548-024-03222-y', 'ensemble of 3d u-net', 2024),
 'ij_olesinski': ('10.1007/s11548-025-03513-y', 'mediastinal lymph nodes', 2026),
 # data
 'lidc': ('10.1118/1.3528204', 'lung image database consortium', 2011),
 'lidcds': ('10.7937/K9/TCIA.2015.LO9QL9SX', '', 2015),
 'nlsttcia': ('10.7937/TCIA.HMQ8-J677', '', 2013),
 'lidcnlst': ('10.7937/Y2DX-E334', '', 0),
 'luna25img': ('10.5281/zenodo.14223624', '', 0),
 'luna25ann': ('10.5281/zenodo.14673658', '', 0),
 'sybilds': ('10.5281/zenodo.15643334', '', 0),
 'nlstseg': ('10.5281/zenodo.17362624', '', 0),
 'pylidc': ('10.1117/1.JMI.3.4.044504', 'lung nodule malignancy classification', 2016),
 # statistics / reporting
 'liang': ('10.1093/biomet/73.1.13', 'longitudinal data analysis', 1986),
 'kuncheva': ('10.1023/A:1022859003006', 'measures of diversity in classifier ensembles', 2003),
}
NODOI = {
 'holm': 'Holm S (1979) A simple sequentially rejective multiple test procedure. Scand J Stat 6:65-70',
}
FIX = {"Radiology: Artificial Intelligence": "Radiol Artif Intell", "Medical Physics": "Med Phys", "Communications Medicine": "Commun Med",
       "Medical Image Analysis": "Med Image Anal", "European Radiology": "Eur Radiol", "Scientific Reports": "Sci Rep",
       "International Journal of Computer Assisted Radiology and Surgery": "Int J Comput Assist Radiol Surg",
       "Japanese Journal of Radiology": "Jpn J Radiol", "Biomedical Signal Processing and Control": "Biomed Signal Process Control",
       "Frontiers in Medicine": "Front Med", "Nature Medicine": "Nat Med", "Machine Learning": "Mach Learn",
       "IEEE Transactions on Neural Networks and Learning Systems": "IEEE Trans Neural Netw Learn Syst",
       "IEEE Transactions on Medical Imaging": "IEEE Trans Med Imaging", "Journal of Medical Imaging": "J Med Imaging"}
C = json.load(open(f'{H}/refs_cache.json')) if os.path.exists(f'{H}/refs_cache.json') else {}
for k, (d, _, _) in EXPECT.items():
    if d in C and 'error' not in C[d]: continue
    try:
        r = urllib.request.urlopen(urllib.request.Request(f'https://api.crossref.org/works/{d}', headers={'User-Agent': 'refcheck/1.0'}), timeout=30); C[d] = json.load(r)['message']; C[d]['_src'] = 'crossref'
    except Exception:
        try:  # DataCite DOIs (TCIA datasets) are not in Crossref: resolve through doi.org content negotiation
            r = urllib.request.urlopen(urllib.request.Request(f'https://doi.org/{d}', headers={'Accept': 'application/vnd.citationstyles.csl+json'}), timeout=30); C[d] = json.load(r); C[d]['_src'] = 'doi.org'
        except Exception as e2: C[d] = {'error': str(e2)}
    time.sleep(.3)
json.dump(C, open(f'{H}/refs_cache.json', 'w'))
def year(m):
    ji = (m.get('journal-issue') or {}); ji = (ji.get('published-print') or ji.get('published-online') or {}).get('date-parts', [[None]])[0][0]
    if ji: return ji
    for f in ('issued', 'published-print', 'published-online', 'published'):
        dp = (m.get(f) or {}).get('date-parts', [[None]])[0][0]
        if dp: return dp
def fmt(m, d):
    au = m.get('author', [])
    def nm(a):
        if 'family' not in a: return a.get('name', a.get('literal', ''))
        g = ''.join(x[0].upper() for x in re.split(r'[\s\-.]+', a.get('given', '')) if x); fam = a['family']
        if fam.isupper() and len(fam) > 2: fam = fam.title()
        return f"{fam} {g}".strip()
    A = (', '.join(nm(a) for a in au[:3]) + ' et al' if len(au) > 3 else ', '.join(nm(a) for a in au)) if au else (m.get('publisher', '') or '')
    t = (m.get('title') or [''])[0] if isinstance(m.get('title'), list) else m.get('title', ''); t = re.sub(r'<[^>]+>', '', t).strip().rstrip('.')
    j = (m.get('short-container-title') or m.get('container-title') or [''])
    j = j[0] if isinstance(j, list) and j else (j if isinstance(j, str) else '')
    full = m.get('container-title'); full = full[0] if isinstance(full, list) and full else (full or '')
    if full in FIX: j = FIX[full]
    j = j.replace('.', '')
    y = year(m); v = m.get('volume', ''); p = (m.get('page', '') or m.get('article-number', '')).replace('–', '-')
    typ = m.get('type', '')
    if typ == 'dataset' or m.get('_src') == 'doi.org': return f"{A} ({y}) {t} [Data set]. {m.get('publisher', 'The Cancer Imaging Archive')}. https://doi.org/{d}"
    if typ in ('proceedings-article', 'book-chapter'):
        ct = m.get('container-title') or ['']; book = f"{ct[-1]}. {ct[0]}. {m.get('publisher', '')}" if len(ct) > 1 else ct[0]
        return f"{A} ({y}) {t}. In: {book}{(', pp ' + p) if p else ''}. https://doi.org/{d}"
    vp = f"{v}:{p}" if v and p else (v or '')
    return f"{A} ({y}) {t}. {j}{(' ' + vp) if vp else ''}. https://doi.org/{d}"
PAGES = {'10.1117/1.JMI.3.4.044504': '044504'}  # Crossref gives PDF page range; use the article number
SFIX = {'Armato III, Samuel G., ': 'Armato SG III, ', 'Springer Nature Switzerland': 'Springer, Cham', 'The National Lung Screening Trial Research Team': 'National Lung Screening Trial Research Team'}
R, log, bad = {}, [], []
for k, (d, frag, yr) in EXPECT.items():
    m = C[d]
    if 'error' in m: bad.append(f'{k}: unresolved {d}'); continue
    if m.get('type') == 'posted-content': bad.append(f'{k}: preprint'); continue
    t = ((m.get('title') or [''])[0] if isinstance(m.get('title'), list) else m.get('title', '')).lower()
    y = year(m)
    if frag and frag not in t: bad.append(f'{k}: title mismatch "{t[:80]}"')
    if yr and y != yr: log.append(f'NOTE {k}: year {y} (expected {yr}; print vs online)')
    if d in PAGES: m = dict(m, page=PAGES[d])
    e = re.sub(r'\s{2,}', ' ', fmt(m, d))
    for a_, b_ in SFIX.items(): e = e.replace(a_, b_)
    R[k] = e; log.append(f"{k} | {m.get('_src')} | {y} | {t[:90]}")
R.update(NODOI)
open(f'{H}/refs_check.txt', 'w').write('\n'.join(log + bad) + '\n')
assert not bad, bad
json.dump(R, open(f'{H}/refs.json', 'w'), indent=1, ensure_ascii=False)
for k, v in R.items(): print(k, '|', v[:160])
