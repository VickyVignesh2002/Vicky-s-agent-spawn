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
