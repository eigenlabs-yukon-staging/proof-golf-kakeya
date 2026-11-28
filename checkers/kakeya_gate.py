"""Organizer-owned gate for Proof Golf: Kakeya.

Reads one declared input from stdin: {"entry": ["<part>", ...]}. The parts, joined, are the base64 text of one zlib
stream holding the entry as JSON (tools/pack.py writes them): the state of the document the entry builds on, the
operations, and the text of earlier entries it needs. The gate applies the entry to the protected paper with the
protected reference verifier (checkers/kakeya.py) and reports:

  passed               every structural check holds, the cut is at least one page
  pages, lines         the score: whole pages (54 lines each) and printed lines of the resulting document
  parent_lines, cut_lines
  parent_state_sha256  SHA-256 of the state the entry builds on (the reviewer matches it with the accepted parent)
  state_sha256         SHA-256 of the resulting state (the next entry builds on it)
  packet_sha256        SHA-256 of the review packet this gate wrote from protected text; the reviewer matches it
                       with the submitted packet.md, so that what is judged is what was scored
  obligation_ids       the questions left to the reviewer

It never sees submitted files and judges no mathematics.
"""
import base64
import binascii
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import zlib

sys.dont_write_bytecode = True
SNAPSHOT = Path("/snapshot/files")
MAX_ENTRY_BYTES = 1048576
MAX_OUTPUT_BYTES = 15000
MAX_OBLIGATIONS = 48
ORDER = ["input", "format", "S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9"]


def encode(data, part=4000):
    packed = base64.b64encode(zlib.compress(data, 9)).decode("ascii")
    return [packed[i:i + part] for i in range(0, len(packed), part)]


def decode(parts):
    try:
        raw = base64.b64decode("".join(parts).encode("ascii"), validate=True)
    except (binascii.Error, UnicodeError):
        raise ValueError("the parts are not base64 text") from None
    stream = zlib.decompressobj()
    try:
        data = stream.decompress(raw, MAX_ENTRY_BYTES + 1)
    except zlib.error:
        raise ValueError("the parts are not a zlib stream") from None
    if len(data) > MAX_ENTRY_BYTES:
        raise ValueError("the entry is larger than %d bytes" % MAX_ENTRY_BYTES)
    if not stream.eof or stream.unused_data or stream.unconsumed_tail:
        raise ValueError("the parts are not exactly one complete zlib stream")
    return data


def parse(data):
    def pairs(items):
        seen = {}
        for key, value in items:
            if key in seen:
                raise ValueError("the key %r is repeated" % key)
            seen[key] = value
        return seen

    def constant(name):
        raise ValueError("%s is not a JSON value" % name)

    try:
        value = json.loads(data.decode("utf-8"), object_pairs_hook=pairs, parse_constant=constant)
    except UnicodeError:
        raise ValueError("the entry is not UTF-8 text") from None
    except RecursionError:
        raise ValueError("the entry is nested too deeply") from None
    except json.JSONDecodeError as exc:
        raise ValueError("the entry is not JSON: %s at line %d" % (exc.msg, exc.lineno)) from None
    if not isinstance(value, dict):
        raise ValueError("the entry is not a JSON object")
    return value


def reference(root):
    spec = importlib.util.spec_from_file_location("kakeya", str(Path(root) / "checkers" / "kakeya.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def clip(text, limit):
    text = " ".join(str(text).split())
    return text if len(text) <= limit else text[:limit - 3] + "..."


def size(value):
    return len(json.dumps(value, sort_keys=True, ensure_ascii=True, separators=(",", ":")))


def run(inputs, root=SNAPSHOT, detail=None):
    """detail, when a dict, receives the packet and the resulting state (used by tools/pack.py, never by the runner)."""
    out = {"passed": False, "pages": -1, "lines": -1, "parent_pages": -1, "parent_lines": -1, "cut_lines": 0,
           "min_cut_lines": -1, "base_pages": -1, "base_lines": -1, "depth": -1, "base": "", "parent_state_sha256": "",
           "state_sha256": "", "packet_sha256": "", "packet_bytes": 0, "entry_sha256": "", "obligations": 0,
           "obligation_ids": [], "first_failed_check": "", "failed_checks": [], "errors": [], "message": ""}

    def fail(check, messages, note):
        out["failed_checks"] = sorted({clip(c, 32) for c, _ in messages}, key=lambda c: (ORDER.index(c) if c in ORDER else 99, c))[:10]
        out["first_failed_check"] = out["failed_checks"][0]
        out["errors"] = [clip("%s: %s" % (c, m), 300) for c, m in messages[:12]]
        out["message"] = clip(note, 300)
        return out

    try:
        K = reference(root)
        directory = str(Path(root) / "checkers")
        paper = K.load_paper(directory)
        base = K.root_state(paper)
        out["base"] = paper["hash"]
        out["base_lines"] = K.lines_of(base["ml"])
        out["base_pages"] = K.pages_of(out["base_lines"])
        out["min_cut_lines"] = K.MIN_CUT_LINES
    except Exception as exc:
        return fail("input", [("input", "the protected bundle could not be loaded (%s)" % type(exc).__name__)],
                    "organizer error: protected bundle unreadable")
    try:
        data = decode(inputs["entry"])
        out["entry_sha256"] = hashlib.sha256(data).hexdigest()
        entry = parse(data)
    except ValueError as exc:
        return fail("input", [("input", str(exc))], "the declared input is not a readable entry")
    try:
        result = K.apply(paper, entry, directory)
    except K.Refused as exc:
        return fail(exc.check, [(exc.check, exc.message)], "structural checks failed: " + exc.check)
    except Exception as exc:
        return fail("format", [("format", "the verifier could not read this entry (%s)" % type(exc).__name__)],
                    "structural checks failed: format")
    out["lines"], out["parent_lines"] = result.get("lines", -1), result.get("parent_lines", -1)
    if not result["ok"]:
        return fail("", result["errors"], "structural checks failed: " + ", ".join(sorted({c for c, _ in result["errors"]})))
    if len(result["obligations"]) > MAX_OBLIGATIONS:
        return fail("S8", [("S8", "the entry raises %d obligations and a review takes at most %d; make a smaller change"
                            % (len(result["obligations"]), MAX_OBLIGATIONS))], "structural checks failed: S8")
    packet = result["packet"].encode("utf-8")
    out.update(passed=True, pages=K.pages_of(result["lines"]), parent_pages=K.pages_of(result["parent_lines"]),
               cut_lines=result["cut"], depth=result["state"]["depth"],
               parent_state_sha256=K.sha(result["parent"]), state_sha256=K.sha(result["state"]),
               packet_sha256=hashlib.sha256(packet).hexdigest(), packet_bytes=len(packet),
               obligations=len(result["obligations"]), obligation_ids=[clip(o["id"], 120) for o in result["obligations"]],
               message="structural checks pass; the obligations are decided in review")
    if size(out) > MAX_OUTPUT_BYTES:
        out["obligation_ids"] = []
        return fail("S8", [("S8", "the obligation list does not fit the gate's answer; make a smaller change")],
                    "structural checks failed: S8")
    if isinstance(detail, dict):
        detail.update(packet=result["packet"], state=result["state"], texts=result["texts"], need=result["need"])
    return out


if __name__ == "__main__":
    print(json.dumps(run(json.load(sys.stdin)), ensure_ascii=True, sort_keys=True))
