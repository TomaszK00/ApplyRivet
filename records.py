"""Local 3.1.0 and 3.3.0 record validation. Never print values, initiate actions or modify input."""
import argparse
import csv
from datetime import date, datetime
import io
import json
import math
from pathlib import Path
import re
import unicodedata
from urllib.parse import urlsplit

VERSION = "applyrivet/3.1.0"
HEADER = "schema,candidate_id,vacancy_id,employer,role,location,url,checked,deadline,pay,status,document_version,last_action,receipt,next_action".split(",")
STATUS = {"shortlisted", "prepared", "awaiting approval", "blocked", "submission uncertain",
          "submitted", "interview", "declined", "withdrawn"}
FIELDS = {
    "profile": "updated language goals experience education qualifications projects source_cv",
    "preferences": "required preferred excluded region currency pay_period pay_basis search_id last_successful_scan_at base_min base_target work_pattern weights review_only",
    "skills": "skills",
}
LISTS = set("goals experience education qualifications projects required preferred excluded skills".split())


def require(ok, field="record"):
    if not ok:
        raise ValueError(field)


def number(x):
    return type(x) is int or type(x) is float and math.isfinite(x)


def clean(s):
    require(isinstance(s, str) and s.strip() and len(s) <= 8192, "text")
    require(all(unicodedata.category(c) not in ("Cc", "Cf", "Cs") for c in s), "control")
    require(not re.search(r"(?i)\S+@\S+\.\S+|<\s*[a-z!]|(?:javascript|vbscript|data)\s*:|-----BEGIN .*PRIVATE KEY|\b(?:password|token|api[_-]?key)\s*[:=]", s), "unsafe text")


def identity(x):
    require(isinstance(x, str) and re.fullmatch(r"[A-Za-z0-9_-]{1,80}", x), "ID")


def day(s):
    require(isinstance(s, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", s), "date")
    date.fromisoformat(s)


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate key")
    return obj


def entry(group, item):
    if group not in ("experience", "education", "skills"):
        return clean(item)
    skill = group == "skills"
    fields = "skill source action outcome ownership confidence" if skill else "description source"
    expected = set(fields.split()) | {"confirmed"}
    if not skill:
        expected.add("dates")
    require(type(item) is dict and set(item) == expected and type(item["confirmed"]) is bool, group)
    for key in fields.split():
        clean(item[key])
    if skill:
        require(item["confidence"] in ("low", "medium", "high"), "confidence")
    else:
        dates = item["dates"]
        require(type(dates) is list and len(dates) == 2, "dates")
        for d in dates:
            if d is not None:
                day(d)
        require(None in dates or dates[0] <= dates[1], "dates")


def preferences(obj):
    identity(obj["search_id"])
    require(type(obj["review_only"]) is bool, "review_only")
    obj["review_only"] = True
    for key in ("region", "work_pattern"):
        if obj[key] is not None:
            clean(obj[key])
    currency = obj["currency"]
    if currency is not None:
        require(isinstance(currency, str) and re.fullmatch("[A-Z]{3}", currency), "currency")
    require(obj["pay_period"] in (None, "hour", "day", "week", "month", "year"), "period")
    require(obj["pay_basis"] in (None, "gross", "net"), "basis")
    lo, hi = obj["base_min"], obj["base_target"]
    for x in (lo, hi):
        if x is not None:
            require(number(x) and x >= 0 and currency and obj["pay_period"] and obj["pay_basis"], "pay")
    require(lo is None or hi is None or lo <= hi, "pay band")
    weights = obj["weights"]
    require(type(weights) is dict, "weights")
    for key, value in weights.items():
        clean(key)
        require(number(value) and value >= 0, "weight")
    require(not weights or any(weights.values()), "zero total")
    stamp = obj["last_successful_scan_at"]
    if stamp is not None:
        require(isinstance(stamp, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,6})?(?:Z|\+00:00)", stamp), "scan")
        datetime.fromisoformat(stamp.replace("Z", "+00:00"))


def validate_json(text, candidate=None, kind=None):
    obj = json.loads(text, object_pairs_hook=unique)
    require(type(obj) is dict and isinstance(obj.get("kind"), str), "object")
    k = obj["kind"]
    require(k in FIELDS and (kind is None or kind == k), "kind")
    require(set(obj) == set(FIELDS[k].split()) | {"schema", "kind", "candidate_id"}, "keys")
    require(obj["schema"] == VERSION, "schema")
    if obj["candidate_id"] is None:
        for key in FIELDS[k].split():
            default = [] if key in LISTS else {} if key == "weights" else None
            require(obj[key] is True if key == "review_only" else obj[key] == default, "template")
        return obj
    identity(obj["candidate_id"])
    require(candidate == obj["candidate_id"], "candidate")
    for group in LISTS.intersection(obj):
        require(type(obj[group]) is list, "list")
        for item in obj[group]:
            entry(group, item)
    if k == "preferences":
        preferences(obj)
    elif k == "profile":
        for key, check in (("updated", day), ("language", clean), ("source_cv", identity)):
            if obj[key] is not None:
                check(obj[key])
    return obj


DATED = "applyrivet/3.3.0"
EVENTS = ["submitted_on", "reply_on", "interview_on", "offer_on"]
EXTENDED = HEADER + EVENTS + ["reviewed_through", "follow_up_on"]
UNSENT = {"shortlisted", "prepared", "awaiting approval", "blocked", "submission uncertain"}


def check_timing(row, today):
    for field in EXTENDED[len(HEADER):]:
        if row[field]:
            day(row[field])
            require(field == "follow_up_on" or row[field] <= today)
    require(row["checked"] <= today)
    sent, status = row["submitted_on"], row["status"]
    if status in UNSENT:
        require(not sent)
    if status in {"submitted", "interview", "offer"}:
        require(sent)
    if status in {"interview", "offer"}:
        require(row[status + "_on"])
    if row["document_version"]:
        identity(row["document_version"])
    events = [row[k] for k in EVENTS if row[k]]
    require(not events or (sent and events == sorted(events)))
    review = row["reviewed_through"]
    require(not review or (sent and review >= sent))


def validate_csv(text, candidate=None, as_of=None):
    today = as_of or date.today().isoformat()
    day(today)
    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    seen, result = set(), []
    try:
        header = next(reader, None)
        require(header in (HEADER, EXTENDED), "header")
        dated = header == EXTENDED
        version = DATED if dated else VERSION
        statuses = STATUS | {"offer"} if dated else STATUS
        for row in reader:
            require(len(row) == len(header) and row[0] == version)
            for cell in row:
                if cell:
                    clean(cell)
                    require(unicodedata.normalize("NFKC", cell).lstrip()[0] not in "=+-@")
            r = dict(zip(header, row))
            identity(r["candidate_id"])
            require(row[1] == candidate and all(row[3:6]) and r["status"] in statuses)
            day(r["checked"])
            if r["deadline"]:
                day(r["deadline"])
            if dated:
                check_timing(r, today)
            url = r["url"]
            keys = []
            employer, role, location = (" ".join(x.casefold().split()) for x in row[3:6])
            if url:
                u = urlsplit(url)
                require(url.startswith("https://") and u.hostname and "." in u.hostname
                        and not any(c in url for c in "@?#\\") and not any(c.isspace() for c in url)
                        and u.port in (None, 443) and re.fullmatch(r"[A-Za-z0-9.-]+", u.hostname))
                require(all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", p) for p in u.hostname.split(".")))
                keys.append(("url", u.hostname, u.path.rstrip("/")))
            if row[2]:
                keys.append(("id", employer, row[2].strip().casefold()))
            if not keys:
                keys.append(("fallback", employer, role, location))
            require(not seen.intersection(keys))
            seen.update(keys)
            result.append(r)
    except (csv.Error, ValueError):
        raise ValueError(f"CSV row {reader.line_num}") from None
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--candidate", help="Expected pseudonym for populated records")
    parser.add_argument("--kind", choices=FIELDS)
    args = parser.parse_args()
    try:
        require(args.file.stat().st_size <= 5_000_000)
        data = args.file.read_bytes().decode("utf-8-sig")
        if args.file.suffix.lower() == ".csv":
            require(args.kind is None)
            validate_csv(data, args.candidate)
        else:
            require(args.file.suffix.lower() == ".json")
            validate_json(data, args.candidate, args.kind)
    except (ValueError, OSError, RecursionError, OverflowError):
        parser.exit(1, "Record rejected. Check the local schema, candidate and field values.\n")
    print("Valid structure. Review content privately before merging. No changes made.")
