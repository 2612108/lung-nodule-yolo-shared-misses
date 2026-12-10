"""Bài 13 equations (native Word OMML), in the order of the @EQ lines in manuscript_src.md. Each matches the code:
(1) detect.link() linking rule; (2) evaluate.match() hit rule; (3) evaluate.froc() / CPM; (4) analyze.py Jaccard and core miss set;
(5) analyze.py GLM (binomial, participant-clustered SE)."""
from omml import v as V, t as T, cat, sub, sup, frac, par, nary, func, norm


def S(b, s): return sub(V(b), V(s))
def bold(x): return f'<m:r><m:rPr><m:sty m:val="b"/></m:rPr><m:t>{x}</m:t></m:r>'


# (1) box b on slice z joins the track whose last box a is on slice z-1 (distances in mm)
eq1 = cat(norm(cat(sub(bold("p"), V("b")), T(" − "), sub(bold("p"), V("a")))), T(" ≤ "),
          func("max", par(cat(func("max", par(cat(S("r", "a"), T(", "), S("r", "b")))), T(", 3 mm")))))
# (2) LUNA16 hit rule
eq2 = cat(T("hit"), par(cat(bold("c"), T(", "), V("j"))), T(" ⇔ "), norm(cat(bold("c"), T(" − "), sub(bold("x"), V("j")))), T(" ≤ "),
          frac(S("d", "j"), T("2")))
# (3) competition performance metric
eq3 = cat(T("CPM"), T(" = "), frac(T("1"), T("7")), nary("∑", cat(V("f"), T(" ∈ "), par(T("1/8, 1/4, 1/2, 1, 2, 4, 8"), "{", "}")), "",
          cat(V("S"), par(V("f")))))
# (4) Jaccard index of miss sets and core miss set (8 versions)
eq4 = cat(sub(V("J"), cat(V("a"), V("b"))), T(" = "), frac(par(cat(S("M", "a"), T(" ∩ "), S("M", "b")), "|", "|"), par(cat(S("M", "a"), T(" ∪ "), S("M", "b")), "|", "|")),
          T(",   "), V("C"), T(" = "), par(cat(V("j"), T(" : "), nary("∑", cat(V("v"), T("=1")), T("8"), cat(T("𝟙"), par(cat(V("j"), T(" ∈ "), S("M", "v"))))), T(" ≥ 6")), "{", "}"))
# (5) adjusted logistic model for core miss
eq5 = cat(func("logit", cat(T("Pr"), par(cat(S("y", "i"), T(" = 1"))))), T(" = "), sub(V("β"), T("0")), T(" + "), sub(V("β"), T("1")), S("u", "i"),
          T(" + "), sub(V("β"), T("2")), func("log", S("d", "i")))
EQS = [eq1, eq2, eq3, eq4, eq5]
