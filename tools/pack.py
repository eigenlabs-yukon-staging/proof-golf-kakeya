#!/usr/bin/env python3
"""Check an entry and write the files that submit it. Standard library only. Run from the repository root.

  python3 tools/pack.py                         build on the paper as published
  python3 tools/pack.py --parent DIR --parent-id ID
                                                build on an accepted entry: DIR holds that entry's submission files
                                                (its state.json), ID is its Yukon submission id
  python3 tools/pack.py --check                 confirm that the files in submission/ agree with one another

You write submission/entry.json:

  {"title": "one line",
   "ops": [{"op": "patch", "unit": "<result>", "from": "<block>", "to": "<block>", "with": ["paragraph", ...], "why": "..."},
           {"op": "remove", "unit": "<result>", "why": "..."},
           {"op": "add", "unit": {"id": "new:<slug>", "kind": "lemma", "label": "<label>", "statement": "...",
                                  "proof": ["paragraph", ...]}, "why": "..."}],
   "sources": [{"key": "Abc99", "citation": "full reference"}]}

This tool runs the protected gate on it, prints the gate's answer, and writes
  submission/packet.md        the review packet (what the reviewer judges; the gate recomputes it and reports its hash)
  submission/state.json       the resulting state with the text of every added block (the next entry builds on it)
  submission/submission.json  the manifest
The hosted evaluator accepts a declared input of at most 16,384 bytes; this tool says so when an entry is too large.
"""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
SUB = ROOT / "submission"
INPUT_LIMIT = 16384


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def canonical_size(value):
    return len(json.dumps(value, sort_keys=True, ensure_ascii=True, separators=(",", ":")))


def claim(answer, parent_id):
    built = ("the paper as published" if not parent_id else "the accepted entry %s" % parent_id)
    return ("packet.md is the review packet of a VALID entry of Proof Golf Kakeya in the sense of rules.md, built on %s "
            "(parent state %s). Every obligation the packet lists holds. "
            "KAKEYA-STATE %s DEPTH %d LINES %d PAGES %d"
            % (built, answer["parent_state_sha256"], answer["state_sha256"], answer["depth"], answer["lines"], answer["pages"]))


def main(argv):
    gate = load("kakeya_gate", ROOT / "checkers" / "kakeya_gate.py")
    K = gate.reference(ROOT)
    directory = str(ROOT / "checkers")
    paper = K.load_paper(directory)
    if "--check" in argv:
        manifest = json.loads((SUB / "submission.json").read_text(encoding="utf-8"))
        checks = [c for c in manifest.get("checks", []) if c.get("check") == "kakeya_gate"]
        detail = {}
        answer = gate.run(checks[0]["inputs"], root=ROOT, detail=detail) if len(checks) == 1 else {"passed": False}
        ok = answer.get("passed") is True
        ok = ok and hashlib.sha256((SUB / "packet.md").read_bytes()).hexdigest() == answer["packet_sha256"]
        state = json.loads((SUB / "state.json").read_text(encoding="utf-8")) if ok else {}
        ok = ok and K.sha(K.compact(state)) == answer["state_sha256"]
        ok = ok and all(K.block_id(r, t) == b for b, (r, t) in state.get("texts", {}).items()) and set(state.get("texts", {})) == set(state["blocks"])
        ok = ok and ("KAKEYA-STATE %s DEPTH %d LINES %d PAGES %d" % (answer["state_sha256"], answer["depth"], answer["lines"], answer["pages"])) in " ".join(map(str, manifest.get("claims", [])))
        print("MATCH: the manifest, packet.md and state.json agree with the gate" if ok else "MISMATCH: run tools/pack.py again")
        return 0 if ok else 1
    parent_state, parent_id, texts = None, None, {}
    if "--parent" in argv:
        pdir = Path(argv[argv.index("--parent") + 1])
        full = json.loads((pdir / "state.json" if pdir.is_dir() else pdir).read_text(encoding="utf-8"))
        if "--parent-id" not in argv:
            print("NOT WRITTEN: --parent needs --parent-id <the parent's Yukon submission id>"); return 1
        parent_id = argv[argv.index("--parent-id") + 1].strip().lower()
        texts = {b: tuple(v) for b, v in full.get("texts", {}).items()}
        parent_state = K.compact(full)
        if parent_state["depth"] == 0:
            parent_state, parent_id, texts = None, None, {}       # the baseline entry is the paper itself
    authored = json.loads((SUB / "entry.json").read_text(encoding="utf-8"))
    entry = {"format": K.ENTRY_FORMAT, "base": paper["hash"], "title": authored.get("title", ""), "parent": parent_state,
             "context": sorted([list(v) for v in texts.values()]), "ops": authored.get("ops", []), "sources": authored.get("sources", [])}
    try:
        trial = K.apply(paper, entry, directory, trim=True)
    except K.Refused as exc:
        print("NOT WRITTEN: %s: %s" % (exc.check, exc.message)); return 1
    if trial["ok"]:
        entry["context"] = sorted([list(texts[b]) for b in trial["need"]])
    data = json.dumps(entry, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    inputs = {"entry": gate.encode(data)}
    detail = {}
    answer = gate.run(inputs, root=ROOT, detail=detail)
    print(json.dumps(answer, indent=1, ensure_ascii=False))
    packed = canonical_size(inputs)
    print("declared input: %d of %d bytes" % (packed, INPUT_LIMIT))
    if not answer["passed"]:
        print("NOT WRITTEN: the structural checks fail, so this entry would get no score."); return 1
    if packed > INPUT_LIMIT or len(inputs["entry"]) > 4:
        print("NOT WRITTEN: the packed entry is larger than the hosted evaluator accepts. Make a smaller change."); return 1
    (SUB / "packet.md").write_text(detail["packet"], encoding="utf-8")
    state = dict(detail["state"])
    known = dict(texts)
    for b, t in detail["texts"].items():
        known[b] = (state["blocks"][b]["r"], t)
    state["texts"] = {b: list(known[b]) for b in sorted(state["blocks"])}
    (SUB / "state.json").write_text(json.dumps(state, ensure_ascii=False, sort_keys=True, indent=0) + "\n", encoding="utf-8")
    manifest = {"version": 1, "title": " ".join(str(entry["title"]).split())[:300], "claims": [claim(answer, parent_id)],
                "experiments": [], "checks": [{"check": "kakeya_gate", "inputs": inputs}]}
    if parent_id:
        manifest["prior_results"] = [{"submission_id": parent_id}]
    (SUB / "submission.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote submission/: %d lines, %d pages (parent %d lines, cut %d), %d obligations, packet %d bytes"
          % (answer["lines"], answer["pages"], answer["parent_lines"], answer["cut_lines"], answer["obligations"], answer["packet_bytes"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
