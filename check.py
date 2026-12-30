import argparse
import csv
import hashlib
import re
from datetime import datetime
from fractions import Fraction
from pathlib import Path


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def primes(bound):
    return [n for n in range(2, bound + 1) if all(n % j for j in range(2, n))]


def finite_checks():
    for p in primes(101):
        lines = sum((t * t - t - 1) % p == 0 for t in range(p))
        require(lines == 1 + (0, 1, -1, -1, 1)[p % 5], f"Line count at {p}")
    powers = {}
    for p in primes(16):
        n = p
        while n <= 16:
            powers[n] = p
            n *= p
    seen = {}
    for n in sorted(powers):
        seen.setdefault(n % 10, n)
    require(list(seen.values()) == [2, 3, 4, 5, 7, 8, 9, 11, 16], "Residue order")
    ranks = [min(9, len({n % 10 for n in powers if n < x})) for x in (16, 17)]
    require(ranks == [8, 9], "Rank formula example")
    for x in range(1, 18):
        response = {}
        for n, p in powers.items():
            h = (n % 10 == 6) - (n % 10 == 0)
            if n < x and h:
                response[p] = response.get(p, 0) + Fraction((x - n) * h, n)
        require(response == ({} if x < 17 else {2: Fraction(1, 16)}), f"Ramp at {x}")
    print("Passed 26 prime line counts, level-ten ranks 8 and 9, and 17 exact witness samples.")


def records():
    with Path(__file__).with_name("PROVENANCE.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    index = {r["id"]: r for r in rows}
    require(len(index) == len(rows) == 39, "Unexpected or duplicate records")
    publishers = {"004", "008", "008-supplement"}
    require({k for k, r in index.items() if r["collection"] == "publisher"} == publishers, "Publisher records")
    for key in publishers:
        require(index[key]["related_doi"] == "10.65323/gf-lab.2026." + key[:3], f"DOI for {key}")
    mail = {"mail-2026-" + day for day in ("04-07", "04-09", "06-02", "06-17", "09-01")}
    require({k for k, r in index.items() if r["collection"] == "correspondence"} == mail, "Correspondence dates")
    require(index["April-PNG"]["collection"] == "attachment", "April attachment")
    for key, row in index.items():
        require(re.fullmatch("[0-9a-f]{64}", row["sha256"]), f"Digest format for {key}")
        if key in mail or key in publishers or key == "April-PNG":
            require(not any(row[k] for k in ("source_commit", "author_date", "commit_date")), key)
        else:
            require(re.fullmatch("[0-9a-f]{40}", row["source_commit"]), f"Source ID for {key}")
            for date in ("author_date", "commit_date"):
                require(datetime.fromisoformat(row[date]).utcoffset() is not None, key)
    return index


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--compare", nargs=2, action="append", default=[], metavar=("RECORD", "FILE"))
    args = parser.parse_args()
    index = records()
    print(f"Manifest format passed for {len(index)} records. File checks require --compare.")
    finite_checks()
    for key, filename in args.compare:
        require(key in index, f"Unknown record {key}")
        digest = hashlib.sha256(Path(filename).read_bytes()).hexdigest()
        require(digest == index[key]["sha256"], f"SHA-256 mismatch for {key}")
        print(f"{key} matches {digest}")


if __name__ == "__main__":
    main()
