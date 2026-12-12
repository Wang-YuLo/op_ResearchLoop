"""Validate ResearchLoop audits and maintain a local experiment journal. Requires Python 3.9+."""
import argparse
from datetime import date, datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import sys

ROUTES = {"exact", "terms", "semantic", "backward", "forward", "cross", "challenge"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(obj, keys, label):
    require(isinstance(obj, dict), f"{label} must be an object")
    for key in keys.split():
        require(isinstance(obj.get(key), str) and obj[key].strip(),
                f"{label}.{key} needs non-empty text")


def level_cap(done, seen, docs):
    if not seen and not done:
        return 0
    routes = {s["route"] for s in done}
    queries = {" ".join(s["query"].casefold().split()) for s in done
               if s["route"] in {"terms", "semantic"}}
    if not {"terms", "semantic"} <= routes or len(queries) < 2:
        return 1
    sources = {" ".join(s["source"].casefold().split()) for s in done}
    if not seen or len(sources) < 2 or not {"backward", "forward"} <= routes or not docs["coverage"].strip():
        return 2
    if not ROUTES <= routes or not docs["comparison"].strip():
        return 3
    if not docs["protocol"].strip() or not docs["review"].strip():
        return 4
    return 5


def assess(record):
    fields(record, "claim scope level status stop_reason", "audit")
    require(record["level"] in {f"G{i}" for i in range(6)}, "Invalid level")
    for key in ("searches", "candidates", "blockers"):
        require(isinstance(record.get(key), list), f"{key} must be an array")
    require(all(isinstance(x, str) and x.strip() for x in record["blockers"]),
            "Each blocker must contain text")
    docs = record.get("documentation")
    require(isinstance(docs, dict) and all(isinstance(docs.get(k), str)
            for k in ("coverage", "comparison", "protocol", "review")), "Invalid documentation")

    done = []
    reviewed = False
    for i, s in enumerate(record["searches"]):
        label = f"searches[{i}]"
        fields(s, "source route date query outcome", label)
        date.fromisoformat(s["date"])
        require(s["route"] in ROUTES | {"local"}, f"{label}: invalid route")
        require(s["outcome"] in {"done", "partial", "failed"}, f"{label}: invalid outcome")
        count = s.get("screened", -1)
        require(count is None or (type(count) is int and count >= 0), f"{label}: invalid screened")
        if s["outcome"] == "done":
            done.append(s)
        if s["outcome"] == "failed":
            require(not count, f"{label}: use partial when some records were reviewed")
        elif count or (count is None and (s["outcome"] == "done" or record["candidates"])):
            reviewed = True
    matches = set()
    for i, c in enumerate(record["candidates"]):
        label = f"candidates[{i}]"
        fields(c, "source access evidence comparison match", label)
        require(reviewed, f"{label}: missing review record")
        require(c["match"] in {"direct", "possible", "partial", "excluded"}, f"{label}: invalid match")
        require(c["access"] in {"full", "abstract", "snippet", "metadata", "unavailable"},
                f"{label}: invalid access")
        if c["match"] == "direct":
            require(c["access"] in {"full", "abstract"}, f"{label}: direct match needs primary evidence")
        matches.add(c["match"])

    cap = level_cap(done, reviewed, docs)
    level = int(record["level"][1])
    usable = min(level, cap)
    if "direct" in matches:
        status = "REFUTED"
    elif "possible" in matches or record["blockers"]:
        status = "UNRESOLVED"
    elif cap == 0:
        status = "UNASSESSED"
    elif usable < 3:
        status = "LIMITED"
    elif usable < 5:
        status = "CANDIDATE"
    else:
        status = "SUPPORTED_IN_SCOPE"
    return {"ok": level <= cap and status == record["status"],
            "max_level": f"G{cap}", "expected_status": status}


WEIGHTS = dict(performance=30, novelty=20, information=20, reproducibility=15, diversity=10, simplicity=5)
BUDGET = dict(improve=40, alternative=25, transfer=15, invert=10, speculative=10)
KINDS = ("init", "note", "audit", "plan", "result", "verify", "reflect", "score")


def unit(value, label):
    require(type(value) in (int, float) and 0 <= value <= 1, f"{label} must be in [0,1]")


def score(data):
    fields(data, "id basis", "score")
    for key in WEIGHTS:
        unit(data.get(key), key)
    return round(sum(weight * data[key] for key, weight in WEIGHTS.items()) / 100, 6)


def allocate(units):
    require(units > 0, "Budget must be a positive integer")
    shares = {k: units * w // 100 for k, w in BUDGET.items()}
    for k in sorted(BUDGET, key=lambda k: -(BUDGET[k] * units % 100))[:units - sum(shares.values())]:
        shares[k] += 1
    return shares


def encode(data):
    return json.dumps(data, ensure_ascii=True, separators=(",", ":"), sort_keys=True, allow_nan=False)


def digest(event):
    return hashlib.sha256(encode(event).encode()).hexdigest()


def state():
    return dict(goal="", rounds=0, reflection_at=0, plans={}, results={}, reviews={}, scores={},
                audits=[], last_note=None, next_step="", events=0, head="start")


def apply_event(s, kind, data):
    require(kind in KINDS and isinstance(data, dict), "Unknown event or invalid payload")
    require((s["events"] == 0) == (kind == "init"), "Initialize a new journal only once")
    if kind == "init":
        fields(data, "goal", kind)
        s["goal"] = data["goal"]
    elif kind == "note":
        fields(data, "topic text", kind)
        s["last_note"] = data
    elif kind == "audit":
        review = assess(data)
        require(review["ok"], "Inconsistent audit " + encode(review))
        s["audits"].append({k: data[k] for k in ("claim", "level", "status")})
    elif kind == "reflect":
        fields(data, "findings next_step", kind)
        s["reflection_at"] = s["rounds"]
        s["next_step"] = data["next_step"]
    else:
        fields(data, "id", kind)
        key = data["id"]
        if kind == "plan":
            fields(data, "hypothesis prediction failure alternative baseline metric protocol", kind)
            unit(data.get("confidence"), "confidence")
            require(data.get("track") in BUDGET, "Choose a track from " + ", ".join(BUDGET))
            require(key not in s["plans"], "Duplicate plan ID. Append a new ID for a revision")
            s["plans"][key] = data
        elif kind == "result":
            fields(data, "outcome observation evidence", kind)
            require(key in s["plans"] and key not in s["results"], "Need a pending plan")
            require(data["outcome"] in ("supported", "failed", "inconclusive", "error"), "Invalid outcome")
            s["results"][key] = data
        elif kind == "verify":
            fields(data, "decision evidence next_step", kind)
            require(key in s["results"] and key not in s["reviews"], "Need an unreviewed result")
            require(data["decision"] in ("confirmed", "rejected", "inconclusive"), "Invalid decision")
            if s["results"][key]["outcome"] in ("error", "inconclusive"):
                require(data["decision"] != "confirmed", "Cannot confirm an error or inconclusive result")
            s["reviews"][key] = data
            s["rounds"] += 1
            s["next_step"] = data["next_step"]
        elif kind == "score":
            require(key in s["reviews"], "Review the result before scoring")
            s["scores"][key] = score(data)
    s["events"] += 1


def replay(path):
    s = state()
    events = []
    with path.open("rb") as stream:
        for line_no, raw in enumerate(stream, 1):
            require(raw.endswith(b"\n"), f"Truncated journal line {line_no}")
            event = json.loads(raw.decode("utf-8"))
            fields(event, "time kind previous hash", f"line {line_no}")
            recorded = event.pop("hash")
            require(recorded == digest(event) and event["previous"] == s["head"],
                    f"Journal integrity error at line {line_no}")
            apply_event(s, event["kind"], event.get("data"))
            s["head"] = recorded
            events.append(dict(event, hash=recorded))
    require(events, "Empty journal")
    return s, events


def summarize(s):
    track_counts = {track: sum(p["track"] == track for p in s["plans"].values()) for track in BUDGET}
    settled = [k for k, r in s["reviews"].items() if r["decision"] == "confirmed"]
    errors = [(s["plans"][k]["confidence"] - int(s["results"][k]["outcome"] == "supported")) ** 2
              for k in settled]
    return dict(goal=s["goal"], events=s["events"], rounds=s["rounds"], head=s["head"],
                pending=[k for k in s["plans"] if k not in s["results"]],
                unreviewed=[k for k in s["results"] if k not in s["reviews"]],
                reflection_due=s["rounds"] >= (s["reflection_at"] // 10 + 1) * 10,
                track_counts=track_counts, scores=s["scores"], calibration_count=len(errors),
                brier=round(sum(errors) / len(errors), 6) if errors else None,
                latest_audit=s["audits"][-1] if s["audits"] else None,
                last_note=s["last_note"], next_step=s["next_step"])


def append_event(path, kind, data):
    s = state() if kind == "init" else replay(path)[0]
    apply_event(s, kind, data)
    event = dict(time=datetime.now(timezone.utc).isoformat(), kind=kind, data=data, previous=s["head"])
    s["head"] = digest(event)
    blob = (encode(dict(event, hash=s["head"])) + "\n").encode()
    with path.open("xb" if kind == "init" else "ab") as stream:
        stream.write(blob)
        stream.flush()
        os.fsync(stream.fileno())
    return summarize(s)


def read_json(source):
    raw = sys.stdin.buffer.read() if source == "-" else Path(source).read_bytes()
    return json.loads(raw.decode("utf-8-sig"))


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog="Use a JSON file or - for stdin.")
    commands = parser.add_subparsers(dest="cmd", required=True)
    commands.add_parser("template", help="Print a blank literature audit")
    commands.add_parser("check", help="Validate a literature audit").add_argument("record")
    commands.add_parser("allocate", help="Split an integer research budget").add_argument("units", type=int)
    for name in (*KINDS, "status", "history"):
        cmd = commands.add_parser(name, help="Read a journal" if name in ("status", "history")
                                  else "Create a journal" if name == "init" else f"Append event of type {name}")
        cmd.add_argument("journal", type=Path)
        if name == "init":
            cmd.add_argument("goal")
        elif name in KINDS:
            cmd.add_argument("record")
    argv = sys.argv[1:]
    if argv == ["--template"]:
        argv = ["template"]
    elif len(argv) == 1 and argv[0] not in commands.choices and not argv[0].startswith("-"):
        argv.insert(0, "check")
    args = parser.parse_args(argv)
    try:
        if args.cmd == "template":
            result = {"claim": "", "scope": "", "searches": [], "candidates": [], "blockers": [],
                      "documentation": {"coverage": "", "comparison": "", "protocol": "", "review": ""},
                      "stop_reason": "", "level": "G0", "status": "UNASSESSED"}
        elif args.cmd == "check":
            result = assess(read_json(args.record))
        elif args.cmd == "allocate":
            result = allocate(args.units)
        elif args.cmd in ("status", "history"):
            current, events = replay(args.journal)
            result = events if args.cmd == "history" else summarize(current)
        else:
            data = {"goal": args.goal} if args.cmd == "init" else read_json(args.record)
            result = append_event(args.journal, args.cmd, data)
        print(json.dumps(result, indent=2, allow_nan=False))
        return 1 if args.cmd == "check" and not result["ok"] else 0
    except (OSError, ValueError, OverflowError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
