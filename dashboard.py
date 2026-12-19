"""Offline aggregate report for one selected tracker. No network or file writes."""
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path
import argparse
import json
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from records import DATED, EVENTS, day, identity, require, validate_csv


def elapsed(start, finish):
    return (date.fromisoformat(finish) - date.fromisoformat(start)).days


def rates(rows, today):
    pending = unknown = eligible = hits = 0
    for r in rows:
        sent, reply, review = r["submitted_on"], r["reply_on"], r["reviewed_through"]
        if elapsed(sent, today) < 14:
            pending += 1
        elif reply:
            eligible += 1
            hits += elapsed(sent, reply) <= 14
        elif r["interview_on"] or r["offer_on"] or not review or elapsed(sent, review) < 14:
            unknown += 1
        else:
            eligible += 1
    return dict(replied_in_14_days=hits, eligible=eligible, pending=pending, unknown=unknown,
                percent=round(100*hits/eligible, 1) if eligible else None, small_sample=eligible < 5)


def feedback(sent, today):
    """Compare fixed submission cohorts after the same 14-day response window."""
    groups = {"recent": [], "previous": []}
    pending = older = 0
    for row in sent:
        age = elapsed(row["submitted_on"], today)
        if age < 14:
            pending += 1
        elif age < 28:
            groups["recent"].append(row)
        elif age < 42:
            groups["previous"].append(row)
        else:
            older += 1
    result = {key: dict(sends=len(rows), **rates(rows, today))
              for key, rows in groups.items()}
    new, old = result["recent"], result["previous"]
    minimum = min(new["eligible"], old["eligible"])
    difference = None
    if minimum >= 5:
        difference = round(100 * (new["replied_in_14_days"] / new["eligible"]
                                  - old["replied_in_14_days"] / old["eligible"]), 1)
    result.update(pending=pending, older=older, change_percentage_points=difference,
                  comparison="unavailable" if not minimum else
                  "small_sample" if minimum < 5 else "descriptive_only")
    return result


def check_overlap(rows):
    # The parser already rejects repeated IDs, URLs and repeated fallback keys.
    groups = defaultdict(list)
    for r in rows:
        key = tuple(" ".join(r[k].casefold().split()) for k in ("employer", "role", "location"))
        groups[key].append(r)
    for group in groups.values():
        if len(group) > 1 and not all(r["vacancy_id"] for r in group):
            require(all(r["url"] for r in group), "ambiguous vacancy")


def trial_review(text, candidate, start, baseline, trial, as_of=None, *, comparable=False):
    """Read only the selected trial. Never emit raw labels or other tracker details."""
    today = date.today().isoformat() if as_of is None else as_of
    day(today)
    day(start)
    identity(baseline)
    identity(trial)
    require(start <= today and type(comparable) is bool)
    require(baseline.casefold() != trial.casefold())
    rows = validate_csv(text, candidate, today)
    check_overlap(rows)
    require(bool(rows) and rows[0]["schema"] == DATED)
    first = date.fromisoformat(start)
    before = first - timedelta(days=14)
    after = first + timedelta(days=14)
    groups = {"baseline": [], "trial": []}
    excluded = 0
    latest = None
    for row in rows:
        if not row["submitted_on"]:
            continue
        sent = date.fromisoformat(row["submitted_on"])
        if before <= sent < first:
            group, expected = "baseline", baseline
        elif first <= sent < after:
            group, expected = "trial", trial
        else:
            excluded += 1
            continue
        label = row["document_version"]
        if label != expected:
            require(label.casefold() != expected.casefold())
            excluded += 1
            continue
        groups[group].append(row)
        latest = sent if latest is None else max(latest, sent)
    review = max(after, latest + timedelta(days=14)) if latest else after
    result = dict(as_of=today, trial_start=start, baseline_start=before.isoformat(),
                  trial_end=(after - timedelta(days=1)).isoformat(),
                  review_on_or_after=review.isoformat(), excluded_sends=excluded,
                  uncertain=sum(r["status"] == "submission uncertain" for r in rows),
                  change_percentage_points=None)
    for key, entries in groups.items():
        result[key] = dict(sends=len(entries), **rates(entries, today))
    old, new = result["baseline"], result["trial"]
    if today < review.isoformat():
        state = "waiting"
    elif not old["sends"] or not new["sends"]:
        state = "empty_group"
    elif old["unknown"] or new["unknown"]:
        state = "missing_evidence"
    elif min(old["eligible"], new["eligible"]) < 5:
        state = "small_sample"
    elif not comparable:
        state = "check_comparability"
    else:
        state = "descriptive_only"
        result["change_percentage_points"] = round(
            100 * (new["replied_in_14_days"] / new["eligible"]
                   - old["replied_in_14_days"] / old["eligible"]), 1)
    if not comparable or state == "waiting":
        for group in (old, new):
            group["percent"] = None
    result["state"] = state
    return result


def dashboard(text, candidate, as_of=None):
    today = date.today().isoformat() if as_of is None else as_of
    day(today)
    rows = validate_csv(text, candidate, today)
    check_overlap(rows)
    statuses = Counter(r["status"] for r in rows)
    deadlines = sum(bool(r["deadline"]) and 0 <= elapsed(today,r["deadline"]) <= 7
                    for r in rows if r["status"] in {"shortlisted","prepared","awaiting approval"})
    result = dict(as_of=today, tracked=len(rows), statuses=dict(sorted(statuses.items())),
                  uncertain=statuses["submission uncertain"], deadlines_next_7_days=deadlines,
                  sent_minimum=statuses["submitted"] + statuses["interview"],
                  response_window=None, by_cv=None, feedback=None)
    if not rows or rows[0]["schema"] != DATED:
        return result
    sent = [r for r in rows if r["submitted_on"]]
    versions = defaultdict(list)
    for row in sent:
        versions[row["document_version"] or "(unlabelled)"].append(row)
    follow = [elapsed(today,r["follow_up_on"]) for r in sent
              if r["status"] in {"submitted","interview"} and r["follow_up_on"]]
    del result["sent_minimum"]
    result.update(milestones={field:sum(bool(r[field]) for r in sent) for field in EVENTS},
                  response_window=rates(sent, today), feedback=feedback(sent, today),
                  by_cv={label:dict(sends=len(items), **rates(items,today))
                         for label,items in sorted(versions.items())},
                  overdue=sum(d < 0 for d in follow), due_next_7_days=sum(0 <= d <= 7 for d in follow))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tracker", type=Path)
    parser.add_argument("--candidate", required=True)
    parser.add_argument("--trial", nargs=3, metavar=("START", "BEFORE", "AFTER"),
                        help="Review a trial by ISO start date and two reserved CV labels")
    parser.add_argument("--comparable", action="store_true",
                        help="Confirm comparable groups for the selected trial")
    args = parser.parse_args()
    try:
        require(args.tracker.stat().st_size <= 5_000_000)
        text = args.tracker.read_bytes().decode("utf-8-sig")
        require(args.trial or not args.comparable)
        if args.trial:
            report = trial_review(text, args.candidate, *args.trial, comparable=args.comparable)
        else:
            report = dashboard(text, args.candidate)
    except (ValueError, OSError, OverflowError):
        parser.exit(1, "No report. Review candidate, schema, dates and possible duplicates privately.\n")
    print(json.dumps(report, indent=2))
