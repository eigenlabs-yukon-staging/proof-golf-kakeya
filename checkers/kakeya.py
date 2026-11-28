"""Reference verifier for Proof Golf: Kakeya. Standard library only.

The paper (arXiv 2502.17655, the part that proves Theorem 1.1) is a protected list of blocks: statements, proof
paragraphs and fixed text. An entry is a short list of operations on the document its parent left: patch a run of
proof paragraphs, remove a result, add a result. This module applies an entry, runs the structural checks, counts
the printed lines of the result at the standard format, lists the obligations a reviewer must judge, and writes
the review packet: the exact text a reviewer needs, cut out of the protected paper by code.

  python3 checkers/kakeya.py score                      printed lines and pages of the paper as published
  python3 checkers/kakeya.py outline                    every unit with its blocks, lines and who cites it
  python3 checkers/kakeya.py show <unit or block id>    protected text
"""
import hashlib
import json
import math
import os
import re
import sys
import types

ENTRY_FORMAT = "kakeya-golf-entry/1"
PAGE_LINES = 54            # one page of the standard format: 10 pt type, 6.5 in x 9 in text block, 12 pt leading
MIN_CUT_LINES = 54         # an entry must print at least one page less than the document it builds on
DISPLAY_PAD = 2.75         # lines one display takes beyond its rows (fitted to the paper's own typeset pages)
STATEMENT_PAD = 1.0
PROOF_PAD = 0.5
HEADING = {"section": 3.0, "subsection": 2.5, "subsubsection": 2.0}
RESULT_KINDS = ("theorem", "lemma", "proposition", "corollary")
KIND_WORD = {"thm": "Theorem", "lem": "Lemma", "prop": "Proposition", "cor": "Corollary", "claim": "Claim",
             "theorem": "Theorem", "lemma": "Lemma", "proposition": "Proposition", "corollary": "Corollary",
             "cited": "Theorem"}
MAX_NEW_BLOCK_CHARS = 12000
DENYLIST = ["2502.17655", "volume estimates for unions of convex sets", "wang and zahl", "wang--zahl", "wang-zahl",
            "wz25", "kakeya set conjecture in three dimensions"]
LABEL = re.compile(r"\\label\{([^}]*)\}")
REF = re.compile(r"\\(?:eqref|ref|cref|Cref)\{([^}]*)\}")
CITE = re.compile(r"\\cite(?:\[[^\]]*\])?\{([^}]*)\}")
DEFERRAL = [
    r"\b(?:the|this|that|their) (?:paper|article|preprint|manuscript|source)\b",
    r"\b(?:original|published|authors'?|author's|base|previous|former|old|replaced|removed|deleted|existing) "
    r"(?:proof|proofs|argument|arguments|derivation|text|version|paper|lemma|paragraph|paragraphs|block|blocks)\b",
    r"\b(?:same|identical) (?:proof|argument|reasoning|derivation) as\b",
    r"\b(?:proof|argument|derivation|reasoning) (?:is|remains|stays|goes|carries over) (?:the same|unchanged|as before|identical|verbatim)\b",
    r"\bas (?:before|in the original|originally|in the base)\b",
    r"\b(?:unchanged|verbatim|mutatis mutandis)\b",
    r"\barxiv\b",
    r"\bleft (?:to|for) the reader\b|\bleft as an exercise\b|\bexercise for the reader\b",
    r"\b(?:proof|proofs|details?|verification|calculation|computation|argument|rest|remainder|remaining cases?|other cases?) "
    r"(?:is |are |was |were )?(?:omitted|left out|skipped|not given|not shown)\b",
    r"\bwe (?:omit|skip|do not give|do not prove)\b|\bomitted\b",
    r"\b(?:todo|tbd|to be completed|to be filled|to be written|placeholder)\b",
    r"\b(?:proof )?(?:sketch|outline)\b|\bsketch of\b|\bidea of (?:the )?proof\b",
    r"\bin (?:brief|outline)\b|\broughly speaking\b|\bheuristically\b",
]
_DEFERRAL = [re.compile(p, re.I) for p in DEFERRAL]
LAYOUT = set("newcommand renewcommand providecommand def edef gdef let DeclareMathOperator vspace hspace vskip hskip "
             "kern mkern mskip moveleft moveright raisebox lower raise small footnotesize scriptsize tiny normalsize "
             "looseness resizebox scalebox parbox minipage multicols columnbreak linebreak newline pagebreak newpage "
             "enlargethispage baselineskip baselinestretch setlength addtolength smash makebox framebox rlap llap "
             "mathrlap mathllap mathclap clap negthinspace negmedspace negthickspace includegraphics input include "
             "tabular tabularx multicolumn hfil hfill hss vfill strut displaystyle textstyle scriptstyle scriptscriptstyle "
             "fontsize selectfont mathchoice footnote footnotetext marginpar caption section subsection subsubsection "
             "paragraph bibitem newtheorem catcode csname expandafter".split())
MATH_ENVS = set("equation equation* align align* aligned gather gather* gathered split multline multline* cases "
                "matrix pmatrix bmatrix vmatrix Vmatrix smallmatrix array itemize enumerate".split())
ENVWRAP = re.compile(r"\\(?:begin|end)\{(?:thm|lem|prop|cor|claim|conj|defn|rem|example|defnConvex|defnConvexPrime|"
                     r"PropWolffHairbrushExpanded|maximalFnBdpThmPrime|GuthGrainsPropRepeat|tubeDoublingTheoremR3Again|"
                     r"weakerPropEquivDELemInformal|factoringConvexSetsPropInformal)\}(?:\[[^\]]*\])?")
HERE = os.path.dirname(os.path.abspath(__file__))


class Refused(Exception):
    def __init__(self, check, message):
        Exception.__init__(self, message)
        self.check, self.message = check, message


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def sha(value):
    return hashlib.sha256(value if isinstance(value, bytes) else canonical(value)).hexdigest()


def norm(text):
    return " ".join((text or "").split())


# ----------------------------------------------------------------------------------------------- the paper

def load_paper(directory=HERE):
    """The protected paper: paper-0.json (units, macros, numbers) plus paper-1.json ... (the blocks)."""
    with open(os.path.join(directory, "paper-0.json"), encoding="utf-8") as f:
        paper = json.load(f)
    blocks = []
    for k in range(1, paper["parts"] + 1):
        with open(os.path.join(directory, "paper-%d.json" % k), encoding="utf-8") as f:
            blocks += json.load(f)
    paper["blocks"] = blocks
    paper["hash"] = sha({"head": {k: v for k, v in paper.items() if k not in ("blocks", "hash")}, "blocks": blocks})
    paper["block"] = {b["id"]: b for b in blocks}
    paper["unit"] = {u["id"]: u for u in paper["units"]}
    return paper


# ----------------------------------------------------------------------------------------------- printed lines

_MODEL = {}


def model(directory=HERE):
    if directory not in _MODEL:
        m = types.ModuleType("printlines")
        with open(os.path.join(directory, "widths.json"), encoding="utf-8") as f:
            m.__dict__["WIDTHS_JSON"] = f.read()
        with open(os.path.join(directory, "printlines.py"), encoding="utf-8") as f:
            exec(compile(f.read(), "printlines", "exec"), m.__dict__)
        _MODEL[directory] = m
    return _MODEL[directory]


def expand(tex, macros):
    for _ in range(3):
        for name, body in macros.items():
            tex = re.sub(r"\\" + name + r"(?![A-Za-z])", lambda _m: body, tex)
    return tex


def block_ml(tex, role, macros, title="", directory=HERE):
    """Printed lines of one block at the standard format, in thousandths of a line (an integer)."""
    if role == "float":
        return 0
    if role == "heading":
        m = re.match(r"\\(section|subsection|subsubsection)", tex)
        return int(round(1000 * (HEADING.get(m.group(1), 2.0) if m else 2.0)))
    pl = model(directory)
    t = expand(tex, macros)
    t = re.sub(r"\\label\{[^}]*\}", "", t)
    t = re.sub(r"\\footnote\{", " {", t)
    t = re.sub(r"\\(?:begin|end)\{split\}", "", t)
    extra, head, font = 0.0, None, "rm"
    m = re.search(r"\\begin\{proof\}(?:\[([^\]]*)\])?", t)
    if m:
        head = (m.group(1) or "Proof") + "."
        t = t[:m.start()] + t[m.end():]
        extra += PROOF_PAD
    t = t.replace("\\end{proof}", "")
    if role == "statement" or ENVWRAP.search(t):
        if role == "statement":
            font = "it"
        head = (title or "Lemma 8.2") + "."
        t = ENVWRAP.sub("", t)
        extra += STATEMENT_PAD
    displays = len(pl.DISPLAY.findall(t))
    return int(round(1000 * (pl.block_lines(t, font, head) + DISPLAY_PAD * displays + extra)))


def lines_of(ml):
    return -(-ml // 1000)


def pages_of(lines):
    return -(-lines // PAGE_LINES)


# ----------------------------------------------------------------------------------------------- state

def root_state(paper):
    return {"v": 1, "base": paper["hash"], "depth": 0, "ml": sum(b["ml"] for b in paper["blocks"]),
            "units": {}, "added": {}, "blocks": {}}


def compact(state):
    """The state code hashes: everything but the texts a state file may carry for later entries."""
    return {k: state[k] for k in ("v", "base", "depth", "ml", "units", "added", "blocks")}


def block_id(role, tex):
    return "a" + hashlib.sha256((role + "\x00" + tex).encode("utf-8")).hexdigest()[:16]


class Doc:
    """The document a state describes: base units (possibly changed or removed) followed by added units."""

    def __init__(self, paper, state, texts=None):
        self.paper, self.texts = paper, dict(texts or {})
        self.units, self.info = {}, {}
        for u in paper["units"]:
            self.units[u["id"]] = list(state["units"].get(u["id"], u["blocks"]))
            self.info[u["id"]] = {"kind": u["kind"], "title": u["title"], "fixed": u["fixed"], "label": u.get("label", "")}
        for uid, meta in state["added"].items():
            self.units[uid] = list(state["units"].get(uid, []))
            self.info[uid] = {"kind": meta["kind"], "title": meta["title"], "fixed": False, "label": meta["label"]}
        self.added = {k: dict(v) for k, v in state["blocks"].items()}

    def meta(self, bid):
        if bid in self.added:
            a = self.added[bid]
            return {"unit": a["u"], "role": a["r"], "ml": a["ml"], "labels": a["l"], "refs": a["x"], "cites": a["c"]}
        return self.paper["block"][bid]

    def tex(self, bid):
        if bid in self.added:
            return self.texts.get(bid)
        return self.paper["block"][bid]["tex"]

    def live(self):
        for uid, blocks in self.units.items():
            for bid in blocks:
                yield uid, bid


# ----------------------------------------------------------------------------------------------- checks on text

def hygiene(tex, where, bibkeys, errors):
    if not isinstance(tex, str) or not tex.strip():
        errors.append(("S6", "%s: empty text" % where)); return
    if len(tex) > MAX_NEW_BLOCK_CHARS:
        errors.append(("S6", "%s: a block is at most %d characters; split it into paragraphs" % (where, MAX_NEW_BLOCK_CHARS)))
    if re.search(r"(?<!\\)%", tex):
        errors.append(("S6", "%s: a TeX comment (%%) would hide text from the count" % where))
    low = tex.lower()
    for bad in DENYLIST:
        if bad in low:
            errors.append(("S6", "%s: cites or names the paper being shortened (%r)" % (where, bad)))
    for pat in _DEFERRAL:
        m = pat.search(tex)
        if m:
            errors.append(("S6", "%s: defers instead of proving (%r); full text only" % (where, m.group(0))))
            break
    for name in set(re.findall(r"\\([A-Za-z]+)", tex)):
        if name in LAYOUT:
            errors.append(("S7", "%s: layout or definition command \\%s" % (where, name)))
    for env in set(re.findall(r"\\begin\{([^}]*)\}", tex)):
        if env not in MATH_ENVS:
            errors.append(("S7", "%s: environment %s is not allowed in new text" % (where, env)))
    if len(re.findall(r"\\begin\{", tex)) != len(re.findall(r"\\end\{", tex)) or tex.count("{") != tex.count("}"):
        errors.append(("S7", "%s: unbalanced braces or environments" % where))
    if re.search(r"\n[ \t]*\n", tex.strip()):
        errors.append(("S7", "%s: a block is one paragraph; put each paragraph in its own block" % where))
    for group in CITE.findall(tex):
        for key in group.split(","):
            if key.strip() not in bibkeys:
                errors.append(("S6", "%s: \\cite{%s} is neither in the paper's bibliography nor in sources" % (where, key.strip())))


def acyclic(edges):
    out, indeg = {}, {}
    for a, b in edges:
        out.setdefault(a, set())
        if b not in out[a]:
            out[a].add(b); indeg[b] = indeg.get(b, 0) + 1
        indeg.setdefault(a, indeg.get(a, 0))
    queue = [n for n, d in indeg.items() if d == 0]
    seen = 0
    while queue:
        n = queue.pop(); seen += 1
        for m in out.get(n, ()):
            indeg[m] -= 1
            if indeg[m] == 0:
                queue.append(m)
    return seen == len(indeg), sorted(n for n, d in indeg.items() if d > 0)


def uses_edges(doc, where):
    """A -> B when a proof block of result B refers to a label that result A defines."""
    edges = set()
    for uid, bid in doc.live():
        if doc.info[uid]["fixed"]:
            continue
        m = doc.meta(bid)
        if m["role"] != "proof":
            continue
        for lab in m["refs"]:
            src = where.get(lab)
            if src and src[0] != uid and not doc.info[src[0]]["fixed"]:
                edges.add((src[0], uid))
    return edges


# ----------------------------------------------------------------------------------------------- apply an entry

def apply(paper, entry, directory=HERE, trim=False):
    """Apply an entry to its parent state. Returns a result dict; raises Refused on the first failed check group."""
    errors = []
    if not isinstance(entry, dict) or entry.get("format") != ENTRY_FORMAT:
        raise Refused("format", "the entry is not a JSON object with format %s" % ENTRY_FORMAT)
    for key in entry:
        if key not in ("format", "base", "title", "parent", "context", "ops", "sources"):
            raise Refused("format", "unknown field %r" % key)
    if entry.get("base") != paper["hash"]:
        raise Refused("S1", "base is not the hash of the protected paper (%s)" % paper["hash"])
    if not isinstance(entry.get("title"), str) or not entry["title"].strip():
        raise Refused("format", "title is missing")
    parent = entry.get("parent")
    root = root_state(paper)
    if parent is None:
        parent = root
    else:
        ok = (isinstance(parent, dict) and set(parent) == set(root) and parent.get("v") == 1 and parent.get("base") == paper["hash"]
              and type(parent.get("depth")) is int and parent["depth"] >= 1 and type(parent.get("ml")) is int and parent["ml"] > 0
              and all(isinstance(parent.get(k), dict) for k in ("units", "added", "blocks")))
        if not ok:
            raise Refused("S2", "parent is not a state of this paper (use null to build on the paper as published)")
    ops = entry.get("ops")
    if not isinstance(ops, list) or len(ops) > 24:
        raise Refused("format", "ops must be a list of at most 24 operations")
    sources = entry.get("sources") or []
    if not isinstance(sources, list) or len(sources) > 8:
        raise Refused("format", "sources must be a list of at most 8 references")
    bibkeys = set(paper["bibkeys"])
    new_sources = []
    for s in sources:
        if not (isinstance(s, dict) and set(s) == {"key", "citation"} and isinstance(s["key"], str) and isinstance(s["citation"], str)
                and re.fullmatch(r"[A-Za-z][A-Za-z0-9]{1,15}", s["key"]) and 20 <= len(s["citation"]) <= 600):
            raise Refused("format", "a source is {key, citation}: a short key and the full bibliographic reference")
        if s["key"] in bibkeys:
            raise Refused("S6", "source key %s is already in the bibliography" % s["key"])
        if any(bad in s["citation"].lower() for bad in DENYLIST):
            raise Refused("S6", "source %s is the paper being shortened" % s["key"])
        bibkeys.add(s["key"]); new_sources.append(s["key"])
    context = entry.get("context") or []
    texts = {}
    for c in context:
        if not (isinstance(c, list) and len(c) == 2 and all(isinstance(x, str) for x in c)):
            raise Refused("format", "context is a list of [role, text] pairs")
        texts[block_id(c[0], c[1])] = c[1]
    try:
        doc = Doc(paper, parent, texts)
    except (KeyError, TypeError, AttributeError):
        raise Refused("S2", "parent state is malformed")
    unknown = [b for b in texts if b not in doc.added]
    if unknown:
        raise Refused("S2", "context holds text that is no block of the parent state")
    before = {bid for _, bid in doc.live()}
    target = paper["target"]

    removed_units, new_units, patched, op_log = [], [], [], []
    new_blocks = {}                     # id -> (unit, role, tex)

    def make(uid, role, tex, where):
        hygiene(tex, where, bibkeys, errors)
        bid = block_id(role, tex if isinstance(tex, str) else "")
        if bid in doc.added or bid in new_blocks:
            errors.append(("S3", "%s: the same text is already a block of the document" % where))
        new_blocks[bid] = (uid, role, tex if isinstance(tex, str) else "")
        return bid

    for k, op in enumerate(ops, 1):
        tag = "op %d" % k
        if not isinstance(op, dict) or op.get("op") not in ("patch", "remove", "add"):
            raise Refused("format", "%s: op must be patch, remove or add" % tag)
        why = op.get("why")
        if not isinstance(why, str) or not why.strip() or len(why) > 1500:
            raise Refused("format", "%s: why is missing (one to 1500 characters: what the change is and why it is sound)" % tag)
        if op["op"] == "patch":
            if set(op) != {"op", "unit", "from", "to", "with", "why"}:
                raise Refused("format", "%s: a patch has unit, from, to, with, why" % tag)
            uid = op["unit"]
            if uid not in doc.units or doc.info[uid]["fixed"] or not doc.units[uid]:
                raise Refused("S3", "%s: %r is not a result of the current document" % (tag, uid))
            cur = doc.units[uid]
            if op["from"] not in cur or op["to"] not in cur:
                raise Refused("S3", "%s: from and to must be blocks of %s in the current document" % (tag, uid))
            i, j = cur.index(op["from"]), cur.index(op["to"])
            if i > j or any((new_blocks[b][1] if b in new_blocks else doc.meta(b)["role"]) != "proof" for b in cur[i:j + 1]):
                raise Refused("S3", "%s: from..to must be a run of proof blocks, in order" % tag)
            if not isinstance(op["with"], list) or len(op["with"]) > 40:
                raise Refused("format", "%s: with is a list of paragraphs (possibly empty)" % tag)
            fresh = [make(uid, "proof", t, "%s paragraph %d" % (tag, n)) for n, t in enumerate(op["with"], 1)]
            gone = cur[i:j + 1]
            doc.units[uid] = cur[:i] + fresh + cur[j + 1:]
            if uid not in patched:
                patched.append(uid)
            op_log.append({"k": k, "op": "patch", "unit": uid, "new": fresh, "gone": gone, "why": why})
        elif op["op"] == "remove":
            if set(op) != {"op", "unit", "why"}:
                raise Refused("format", "%s: a remove has unit, why" % tag)
            uid = op["unit"]
            if uid not in doc.units or doc.info[uid]["fixed"] or not doc.units[uid]:
                raise Refused("S3", "%s: %r is not a result of the current document" % (tag, uid))
            if uid == target:
                raise Refused("S4", "%s: the target %s cannot be removed" % (tag, target))
            if uid in patched or uid in new_units:
                raise Refused("S3", "%s: %s is changed by an earlier operation of this entry" % (tag, uid))
            op_log.append({"k": k, "op": "remove", "unit": uid, "gone": doc.units[uid], "why": why})
            removed_units.append(uid)
            doc.units[uid] = []
        else:
            u = op.get("unit")
            if set(op) != {"op", "unit", "why"} or not isinstance(u, dict):
                raise Refused("format", "%s: an add has unit, why" % tag)
            kind = u.get("kind")
            want = {"id", "kind", "label", "statement", "proof"} if kind in RESULT_KINDS else {"id", "kind", "label", "statement", "ref"}
            if kind not in RESULT_KINDS + ("cited",) or set(u) != want:
                raise Refused("format", "%s: a new unit has id, kind (theorem, lemma, proposition, corollary), label, statement, "
                                        "proof; a cited theorem has kind cited and ref in place of proof" % tag)
            uid = u["id"]
            if not isinstance(uid, str) or not re.fullmatch(r"new:[a-z0-9][a-z0-9-]{0,39}", uid) or uid in doc.units:
                raise Refused("S3", "%s: id must be new:<lowercase slug> and unused" % tag)
            if not isinstance(u["label"], str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9:_-]{0,60}", u["label"]):
                raise Refused("format", "%s: label must be a LaTeX label name" % tag)
            if not isinstance(u["statement"], str):
                raise Refused("format", "%s: statement must be text" % tag)
            title = "%s N%d.%d" % (KIND_WORD[kind], parent["depth"] + 1, len(new_units) + 1)
            blocks = [make(uid, "statement", "\\label{%s}\n%s" % (u["label"], u["statement"]) if isinstance(u["statement"], str) else "",
                           "%s statement" % tag)]
            if kind == "cited":
                r = u["ref"]
                if not (isinstance(r, dict) and set(r) == {"key", "locator", "quote"} and all(isinstance(v, str) and v.strip() for v in r.values())
                        and r["key"] in bibkeys and len(r["locator"]) <= 200 and len(r["quote"]) <= 4000):
                    raise Refused("S6", "%s: ref is {key, locator, quote} with key in the bibliography or in sources" % tag)
                if any(bad in (r["locator"] + " " + r["quote"]).lower() for bad in DENYLIST):
                    raise Refused("S6", "%s: the cited theorem is the paper being shortened" % tag)
            else:
                if not isinstance(u["proof"], list) or not 1 <= len(u["proof"]) <= 60:
                    raise Refused("S6", "%s: proof is a list of one to 60 paragraphs" % tag)
                blocks += [make(uid, "proof", t, "%s proof paragraph %d" % (tag, n)) for n, t in enumerate(u["proof"], 1)]
            doc.units[uid] = blocks
            doc.info[uid] = {"kind": kind, "title": title, "fixed": False, "label": u["label"],
                             "ref": u.get("ref") if kind == "cited" else None}
            new_units.append(uid)
            op_log.append({"k": k, "op": "add", "unit": uid, "new": blocks, "why": why})

    for uid in patched:
        if not any((new_blocks[b][1] if b in new_blocks else doc.meta(b)["role"]) == "proof" for b in doc.units[uid]):
            errors.append(("S3", "patches leave %s with no proof; remove the unit or add one with a proof" % uid))
    # blocks of this entry: metadata and cost
    for bid, (uid, role, tex) in new_blocks.items():
        title = doc.info[uid]["title"] if role == "statement" else ""
        try:
            ml = block_ml(tex, role, paper["macros"], title, directory)
        except Exception:
            errors.append(("S8", "the text of a new block of %s cannot be measured (malformed TeX)" % uid)); ml = 10 ** 9
        doc.added[bid] = {"u": uid, "r": role, "ml": ml, "l": LABEL.findall(tex), "x": sorted(set(REF.findall(tex))),
                          "c": sorted({key.strip() for g in CITE.findall(tex) for key in g.split(",")})}
        doc.texts[bid] = tex
    after = {bid for _, bid in doc.live()}
    gone = sorted(before - after)
    fresh = [b for b in new_blocks if b in after]
    for b in new_blocks:
        if b not in after:
            errors.append(("S3", "an operation adds text that a later operation of the same entry removes"))
            break
    # labels of the resulting document
    where, dup = {}, []
    for uid, bid in doc.live():
        m = doc.meta(bid)
        for lab in m["labels"]:
            if lab in where:
                dup.append(lab)
            where[lab] = (uid, bid, m["role"])
    for lab in sorted(set(dup)):
        errors.append(("S5", "label %s is defined twice in the resulting document" % lab))
    gone_labels = {}
    for bid in gone:
        m = doc.meta(bid) if bid in doc.added else paper["block"][bid]
        for lab in m["labels"]:
            gone_labels[lab] = bid
    exposition = set(paper["exposition_labels"])
    # S5: references of the new text
    for bid in fresh:
        uid, role, tex = new_blocks[bid]
        for lab in doc.added[bid]["x"]:
            src = where.get(lab)
            if not src:
                errors.append(("S5", "new text of %s refers to %s, which the resulting document does not define" % (uid, lab)))
            elif src[0] != uid and src[2] == "proof":
                errors.append(("S5", "new text of %s refers to %s, which sits inside the proof of %s; cite statements, "
                                     "definitions and fixed text only" % (uid, lab, src[0])))
    # obligations
    obligations, need = [], set()
    same_statement = set()
    for lab, old in gone_labels.items():
        src = where.get(lab)
        if src and src[1] in new_blocks:
            old_tex = doc.tex(old) if old in doc.added else paper["block"][old]["tex"]
            if old_tex is not None and norm(ENVWRAP.sub("", old_tex)) == norm(new_blocks[src[1]][2]) and src[2] == "statement":
                same_statement.add(lab)
    for op in op_log:
        uid = op["unit"]
        if op["op"] == "patch":
            oid = "O-patch:%s" % uid
            if oid not in [o["id"] for o in obligations]:
                obligations.append({"id": oid, "kind": "patch", "unit": uid})
        elif op["op"] == "add":
            kind = doc.info[uid]["kind"]
            obligations.append({"id": ("O-cite:%s" if kind == "cited" else "O-proof:%s") % uid, "kind": "cite" if kind == "cited" else "proof", "unit": uid})
    for key in new_sources:
        obligations.append({"id": "O-source:%s" % key, "kind": "source", "key": key})
    for uid, bid in doc.live():
        if bid in new_blocks:
            continue
        m = doc.meta(bid)
        for lab in m["refs"]:
            if lab in gone_labels:
                if lab in where:
                    if lab in same_statement:
                        continue
                    obligations.append({"id": "O-ref:%s@%s" % (lab, bid), "kind": "ref", "label": lab, "block": bid, "unit": uid})
                    need.add(bid)
                elif doc.info[uid]["fixed"]:
                    obligations.append({"id": "O-frame:%s@%s" % (lab, bid), "kind": "frame", "label": lab, "block": bid, "unit": uid,
                                        "was": gone_labels[lab]})
                    need.add(gone_labels[lab])
                else:
                    errors.append(("S5", "block %s of %s still refers to %s, which this entry removes; patch that paragraph "
                                         "or keep the label alive" % (bid, uid, lab)))
            elif lab not in where and lab not in exposition:
                errors.append(("S5", "block %s of %s refers to the undefined label %s" % (bid, uid, lab)))
    # S9: no circular use among results
    ok, loop = acyclic(uses_edges(doc, where))
    if not ok:
        base_ok, _ = acyclic(uses_edges(Doc(paper, root), {lab: (b["unit"], b["id"], b["role"]) for b in paper["blocks"] for lab in b["labels"]}))
        if base_ok:
            errors.append(("S9", "the results now use one another in a circle: %s" % ", ".join(loop[:8])))
    # context needed to print the packet
    for uid in patched:
        need.update(doc.units[uid])
    for op in op_log:
        need.update(op.get("gone", []) if op["op"] == "patch" else op.get("gone", [])[:1])
    cited_labels = sorted({lab for bid in fresh for lab in doc.added[bid]["x"] if lab in where and where[lab][1] not in new_blocks
                           and where[lab][0] != new_blocks[bid][0]})
    for lab in cited_labels:
        need.add(where[lab][1])
    for lab in set(o["label"] for o in obligations if o["kind"] == "ref"):
        need.add(gone_labels[lab])
    missing = sorted(b for b in need if b in doc.added and b not in doc.texts)
    if missing:
        errors.append(("S2", "context must carry the text of these blocks of earlier entries: %s" % ", ".join(missing[:10])))
    extra = sorted(b for b in texts if b not in need)
    if extra and not trim:
        errors.append(("S2", "context carries text this entry does not need (%d blocks); pack again" % len(extra)))
    # score
    ml = parent["ml"] - sum((doc.added[b]["ml"] if b in doc.added else paper["block"][b]["ml"]) for b in gone) \
        + sum(doc.added[b]["ml"] for b in fresh)
    lines, parent_lines = lines_of(ml), lines_of(parent["ml"])
    cut = parent_lines - lines
    if not ops:
        if entry.get("parent") is not None:
            errors.append(("S8", "an entry with a parent must change the document"))
    elif cut < MIN_CUT_LINES:
        errors.append(("S8", "the entry prints %d lines against %d for its parent: a cut of %d, and at least %d (one page) is required"
                       % (lines, parent_lines, cut, MIN_CUT_LINES)))
    if errors:
        seen, uniq = set(), []
        for e in errors:
            if e not in seen:
                seen.add(e); uniq.append(e)
        return {"ok": False, "errors": uniq, "lines": lines, "parent_lines": parent_lines}
    # the resulting state
    state = {"v": 1, "base": paper["hash"], "depth": parent["depth"] + (1 if ops else 0), "ml": ml,
             "units": {}, "added": {}, "blocks": {}}
    base_units = paper["unit"]
    for uid, blocks in doc.units.items():
        if uid in base_units:
            if blocks != base_units[uid]["blocks"]:
                state["units"][uid] = blocks
        elif blocks:
            state["units"][uid] = blocks
            state["added"][uid] = {"kind": doc.info[uid]["kind"], "title": doc.info[uid]["title"], "label": doc.info[uid]["label"]}
    for bid in after:
        if bid in doc.added:
            state["blocks"][bid] = doc.added[bid]
    result = {"ok": True, "errors": [], "state": state, "parent": compact(parent), "lines": lines, "parent_lines": parent_lines,
              "cut": cut, "obligations": obligations, "fresh": fresh, "gone": gone,
              "need": sorted(b for b in need if b in texts),
              "texts": {b: doc.texts[b] for b in state["blocks"] if b in doc.texts}}
    result["packet"] = packet(paper, entry, doc, result, op_log, where, gone_labels, cited_labels, new_blocks)
    return result


# ----------------------------------------------------------------------------------------------- the review packet

def packet(paper, entry, doc, result, op_log, where, gone_labels, cited_labels, new_blocks):
    """The text a reviewer judges, cut from the protected paper and the declared entry by code."""
    state, parent = result["state"], result["parent"]
    out = []
    w = out.append

    def text_of(bid):
        if bid in doc.texts:
            return doc.texts[bid]
        return paper["block"][bid]["tex"]

    def show(bid, mark=""):
        w("[%s%s]" % (mark, bid)); w(text_of(bid)); w("")

    w("# Review packet: Proof Golf Kakeya")
    w("")
    w("Written by the protected gate from the protected paper and the declared entry. Block ids `b....` are text of the "
      "paper as published; ids `a....` are text added by entries; NEW marks text this entry adds.")
    w("")
    w("- entry: %s" % norm(entry["title"])[:300])
    w("- paper (base): %s" % paper["hash"])
    if entry.get("parent") is None:
        w("- builds on: the paper as published (state %s), %d lines, %d pages" % (sha(parent), result["parent_lines"], pages_of(result["parent_lines"])))
    else:
        w("- builds on: accepted state %s (depth %d), %d lines, %d pages" % (sha(parent), parent["depth"], result["parent_lines"], pages_of(result["parent_lines"])))
    w("- resulting state: %s (depth %d), %d lines, %d pages" % (sha(state), state["depth"], result["lines"], pages_of(result["lines"])))
    w("- cut: %d lines (an entry must cut at least %d, one page)" % (result["cut"], MIN_CUT_LINES))
    w("- obligations: %d" % len(result["obligations"]))
    w("")
    w("## Operations")
    for op in op_log:
        uid = op["unit"]
        info = doc.info[uid]
        w("")
        w("### Operation %d: %s `%s` (%s)" % (op["k"], op["op"], uid, info["title"]))
        w("")
        w("Submitter's reason (a hint, never evidence): %s" % norm(op["why"]))
        w("")
        if op["op"] == "remove":
            old = op["gone"]
            w("Removed: the statement below and its %d proof blocks (%d lines)." % (len(old) - 1, lines_of(sum(doc.meta(b)["ml"] if b in doc.added else paper["block"][b]["ml"] for b in old))))
            w("")
            show(old[0], "REMOVED ")
        elif op["op"] == "add":
            w("New %s, label `%s`, printed as %s." % (info["kind"], info["label"], info["title"]))
            if info.get("ref"):
                r = info["ref"]
                w("")
                w("Cited from `%s`, at: %s" % (r["key"], norm(r["locator"])))
                w("Quote: %s" % norm(r["quote"]))
            w("")
            for b in op["new"]:
                show(b, "NEW ")
        else:
            w("Removed by this operation (%d blocks):" % len(op["gone"]))
            w("")
            for b in op["gone"]:
                show(b, "REMOVED ")
    for uid in [o["unit"] for o in result["obligations"] if o["kind"] == "patch"]:
        w("")
        w("### `%s` (%s) after this entry, in full" % (uid, doc.info[uid]["title"]))
        w("")
        for b in doc.units[uid]:
            show(b, "NEW " if b in new_blocks else "")
    w("")
    w("## Obligations")
    shown_labels = set()
    for o in result["obligations"]:
        w("")
        w("### %s" % o["id"])
        w("")
        if o["kind"] == "patch":
            w("Is the proof of `%s` printed above under \"after this entry, in full\" a complete and correct proof of its statement?" % o["unit"])
        elif o["kind"] == "proof":
            w("Is the proof of the new unit `%s` (operation above) a complete and correct proof of its statement?" % o["unit"])
        elif o["kind"] == "cite":
            w("Does the cited source state the new unit `%s` at the given place, as quoted, and is the statement a faithful reading of the quote?" % o["unit"])
        elif o["kind"] == "source":
            s = [s for s in entry["sources"] if s["key"] == o["key"]][0]
            w("New bibliography entry `%s`: %s" % (o["key"], norm(s["citation"])))
            w("Is this a real published work that appeared before 25 February 2025 and does not rest on the paper being shortened, and does it state what the new text takes from it?")
        elif o["kind"] == "ref":
            src = where[o["label"]]
            w("The kept passage below (block %s of `%s`) refers to `%s`. That label was defined by text this entry removes and is now defined by the new block %s of `%s`. Does the passage still hold, read with the new text in place of the old?" % (o["block"], o["unit"], o["label"], src[1], src[0]))
            w("")
            if o["label"] not in shown_labels:
                shown_labels.add(o["label"])
                w("Old text of `%s`:" % o["label"]); w("")
                show(gone_labels[o["label"]], "REMOVED ")
                w("New text of `%s`:" % o["label"]); w("")
                show(src[1], "NEW ")
            else:
                w("(Old and new text of `%s`: printed under the first obligation for this label.)" % o["label"]); w("")
            w("Kept passage:"); w("")
            show(o["block"])
        elif o["kind"] == "frame":
            w("The fixed passage below (block %s of `%s`) refers to `%s`, which this entry removes and does not define again. Accept only if the passage is navigation or commentary and no step of the proof of the target rests on it." % (o["block"], o["unit"], o["label"]))
            w("")
            w("Removed text of the label:"); w("")
            show(o["was"], "REMOVED ")
            w("Fixed passage:"); w("")
            show(o["block"])
    w("")
    w("## Text the new blocks refer to")
    w("")
    if not cited_labels:
        w("The new text refers to nothing outside its own unit.")
    printed = set()
    for lab in cited_labels:
        uid, bid, role = where[lab]
        w("`%s` is defined in block %s of `%s` (%s), %s:" % (lab, bid, uid, doc.info[uid]["title"], role))
        w("")
        if bid in printed:
            w("(printed above)"); w("")
        else:
            printed.add(bid); show(bid)
    kept = []
    for o in result["obligations"]:
        if o["kind"] == "patch":
            for b in doc.units[o["unit"]]:
                if b not in new_blocks:
                    for lab in doc.meta(b)["refs"]:
                        src = where.get(lab)
                        if src and src[2] == "statement" and src[0] != o["unit"] and src[1] not in printed and src[1] not in new_blocks \
                                and (src[1] not in doc.added or src[1] in doc.texts):
                            printed.add(src[1]); kept.append((lab, src))
    if kept:
        w("## Statements the kept paragraphs of the patched proofs cite")
        w("")
        for lab, (uid, bid, role) in kept:
            w("`%s`, block %s of `%s` (%s):" % (lab, bid, uid, doc.info[uid]["title"]))
            w("")
            show(bid)
    return "\n".join(out).rstrip("\n") + "\n"


# ----------------------------------------------------------------------------------------------- command line

def main(argv):
    paper = load_paper()
    root = root_state(paper)
    if len(argv) >= 2 and argv[1] == "score":
        sys.dont_write_bytecode = True
        lines = lines_of(root["ml"])
        print("paper %s\nstate %s\nlines %d\npages %d" % (paper["hash"], sha(root), lines, pages_of(lines)))
        return 0
    if len(argv) >= 2 and argv[1] == "outline":
        cited = {}
        where = {lab: b["unit"] for b in paper["blocks"] for lab in b["labels"]}
        for b in paper["blocks"]:
            for lab in b["refs"]:
                if lab in where and where[lab] != b["unit"]:
                    cited.setdefault(where[lab], set()).add(b["unit"])
        for u in paper["units"]:
            ml = sum(paper["block"][b]["ml"] for b in u["blocks"])
            print("%-36s %-18s %-5s blocks %3d (%s..%s) lines %7.1f cited by %d units" % (
                u["id"], u["title"], "fixed" if u["fixed"] else "", len(u["blocks"]), u["blocks"][0], u["blocks"][-1], ml / 1000.0,
                len(cited.get(u["id"], ()))))
        return 0
    if len(argv) >= 3 and argv[1] == "show":
        ids = paper["unit"][argv[2]]["blocks"] if argv[2] in paper["unit"] else [argv[2]]
        for bid in ids:
            b = paper["block"][bid]
            print("[%s] %s %s, %.1f lines\n%s\n" % (bid, b["unit"], b["role"], b["ml"] / 1000.0, b["tex"]))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
