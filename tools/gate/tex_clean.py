r"""Make text from web services safe to put in a BibTeX file.

LaTeX can read files or run programs through commands such as \input and \write18, so only accents,
simple formatting and common symbols keep their backslash. Everything else becomes plain text.
"""
import re

COMMANDS = set("""
c v u H k r d b t i j o O l L aa AA ae AE oe OE ss dh DH th TH dj DJ ng NG
emph textit textbf textrm textsc textsf texttt textsuperscript textsubscript textendash textemdash textquoteright
mathrm mathbf mathit mathcal mathbb rm it bf sc em
alpha beta gamma delta epsilon varepsilon zeta eta theta kappa lambda mu nu xi pi rho sigma tau phi varphi chi psi omega
Gamma Delta Theta Lambda Xi Pi Sigma Phi Psi Omega
times cdot pm leq geq le ge approx sim infty to rightarrow ell sqrt frac
""".split())
SYMBOLS = set("\"'`^~=.&%$#_-, ")
TYPES = set("""article book booklet inbook incollection inproceedings conference manual mastersthesis phdthesis misc
proceedings techreport unpublished online software dataset report thesis collection patent periodical""".split())
ALIASES = {
    "journal-article": "article", "journal article": "article", "review": "article", "proceedings-article": "inproceedings",
    "conference-paper": "inproceedings", "conference paper": "inproceedings", "book-chapter": "incollection",
    "monograph": "book", "dissertation": "phdthesis",
}


def _command(match):
    name = match.group(1)
    if name in COMMANDS or name in SYMBOLS:
        return match.group()
    return " " + (name if name.isalpha() else "")   # the space stops two harmless parts joining into a command


def clean(value):
    text = re.sub(r"[\x00-\x1f\x7f]+", " ", str(value))
    text = re.sub(r"\^{2,}", "^", text)             # ^^5c is another way to write a backslash
    text = re.sub(r"\\([A-Za-z]+|.|$)", _command, text)
    out, opened = [], []
    for ch in text:                                 # BibTeX counts every brace, so they must match
        if ch == "{":
            opened.append(len(out))
        elif ch == "}":
            if opened:
                opened.pop()
            else:
                ch = " "
        out.append(ch)
    for i in opened:
        out[i] = " "
    return "".join(out).strip()


def entry_type(value):
    name = str(value or "article").strip().lower()
    name = ALIASES.get(name, name)
    return name if name in TYPES else "misc"


def entry_key(value):
    return re.sub(r"[\s{}(),\\%#~\"'=^]+", "", str(value)) or "unknown"


MATH = COMMANDS | set("""
zeta iota upsilon omicron varpi varrho varsigma vartheta varkappa digamma Upsilon
left right middle big Big bigg Bigg bigl bigr Bigl Bigr biggl biggr Biggl Biggr bigm Bigm
langle rangle lfloor rfloor lceil rceil lbrace rbrace lbrack rbrack lvert rvert lVert rVert vert Vert mid nmid parallel
sum prod coprod int iint iiint oint bigcup bigcap bigoplus bigotimes bigvee bigwedge limits nolimits
lim limsup liminf sup inf max min arg det dim ker deg gcd hom exp log ln lg sin cos tan cot sec csc arcsin arccos arctan
sinh cosh tanh coth Pr bmod pmod mod operatorname DeclareMathOperator
dfrac tfrac cfrac binom dbinom tbinom over choose atop stackrel overset underset substack
hat widehat tilde widetilde bar overline underline vec dot ddot dddot check breve acute grave mathring
overbrace underbrace overrightarrow overleftarrow boxed phantom hphantom vphantom
pm mp div ast star circ bullet oplus ominus otimes oslash odot cup cap sqcup sqcap uplus setminus wedge vee land lor lnot neg
neq ne equiv simeq cong propto ll gg lll ggg prec succ preceq succeq subset supset subseteq supseteq subsetneq supsetneq
in notin ni leqslant geqslant lesssim gtrsim asymp doteq models vdash dashv perp top bot triangleq coloneqq
gets leftarrow Rightarrow Leftarrow leftrightarrow Leftrightarrow longrightarrow longleftarrow Longrightarrow Longleftarrow
longleftrightarrow Longleftrightarrow iff implies impliedby mapsto longmapsto uparrow downarrow updownarrow Uparrow Downarrow
nearrow searrow swarrow nwarrow hookrightarrow hookleftarrow rightharpoonup leftharpoonup rightleftharpoons xrightarrow xleftarrow
forall exists nexists emptyset varnothing partial nabla hbar imath jmath Re Im wp aleph beth angle triangle square Box Diamond
therefore because prime backprime dagger ddagger ldots cdots vdots ddots dots dotsc dotsb dotsm dotsi colon cdotp
quad qquad thinspace medspace thickspace negthinspace enspace displaystyle textstyle scriptstyle scriptscriptstyle
mathsf mathtt mathscr mathfrak mathnormal boldsymbol bm pmb text mbox not
nonumber notag tag begin end hline
""".split()) - {"DeclareMathOperator"}
ENVIRONMENTS = set("""matrix pmatrix bmatrix Bmatrix vmatrix Vmatrix smallmatrix array cases aligned alignedat gathered split
align align* gather gather* equation equation* multline multline* eqnarray eqnarray*""".split())


def safe_math(text):
    r"""True when a formula uses only known commands. \begin{x} runs the command \x, so its name is checked too."""
    names = re.findall(r"\\([A-Za-z]+|.|$)", text, re.S)
    blocks = re.findall(r"\\(?:begin|end)(?![A-Za-z])(?:\{([A-Za-z]+\*?)\})?", text)
    return "^^" not in text and all(len(n) == 1 and not n.isalpha() or n in MATH for n in names) and all(b in ENVIRONMENTS for b in blocks)


PAGE_BREAKS = (r"\newpage", r"\pagebreak", r"\clearpage")


def _as_lines(text):
    # Escaped line by line. A code block may be printed with "verbatim", which the text could close.
    return {"t": "LineBlock", "c": [[{"t": "Code", "c": [["", [], []], line]}] for line in text.splitlines() or [""]]}


def safe_document(node, changed):
    """Check a document that Pandoc has parsed to JSON. Unsafe LaTeX is shown as text and added to `changed`."""
    if isinstance(node, list):
        return [safe_document(x, changed) for x in node]
    if not isinstance(node, dict):
        return node
    if "pandoc-api-version" in node and "header-includes" in node["meta"]:
        changed.append("header-includes")           # it would go into the LaTeX setup part
        node = {**node, "meta": {k: v for k, v in node["meta"].items() if k != "header-includes"}}
    kind, no_attributes = node.get("t"), ["", [], []]
    if kind == "CodeBlock" and re.search(r"\\end\s*\{", node["c"][1]):
        return _as_lines(node["c"][1])
    if kind == "Math" and not safe_math(node["c"][1]):
        changed.append(node["c"][1])
        return {"t": "Code", "c": [no_attributes, node["c"][1]]}
    # No inline LaTeX is kept: \i followed by the plain text "nput" would join into \input.
    if kind in ("RawInline", "RawBlock") and not node["c"][0].startswith("html") and not (
            kind == "RawBlock" and node["c"][1].strip() in PAGE_BREAKS):
        changed.append(node["c"][1])
        return {"t": "Code", "c": [no_attributes, node["c"][1]]} if kind == "RawInline" else _as_lines(node["c"][1])
    return {k: safe_document(v, changed) for k, v in node.items()}


def markdown(value):
    """Make one line of text from a web service show as plain text in Markdown."""
    return re.sub(r"([\\`*_{}\[\]<>#$!|~^@&])", r"\\\1", re.sub(r"[\x00-\x20\x7f]+", " ", str(value)).strip())
