"""Build the number of sentenced prisoners in US state and federal prisons at the end of each year, 1925-2023.

Sources (Bureau of Justice Statistics, National Prisoner Statistics), kept in archive/:
  bjs-prisoners-1925-81-table1.csv   Table 1 of "Prisoners 1925-81" (NCJ 85861), transcribed from
                                     bjs-prisoners-1925-81.pdf: number and rate per 100,000 residents, by sex.
                                     The 1927 total is printed as 109,983; the sum of the parts and the later
                                     Historical Statistics report (NCJ 111098) give 109,346, used here.
  p12tar9112f01.csv                  "Prisoners in 2012", figure 1: yearend sentenced prisoners, 1978-2012
  p13t05.csv                         "Prisoners in 2013", table 5: imprisonment rates, 2003-2013
  p23stf01.csv, p23stt05.csv         "Prisoners in 2023": sentenced prisoners and imprisonment rates, 2013-2023

Each year takes the latest report that covers it. Writes data/prisoners.csv. Standard library only.
Run: python3 scripts/build.py
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "archive"


def bjs_rows(name):
    """Rows of a BJS CSV whose first cell is a year (footnote marks like 2013/d stripped)."""
    text = (A / name).read_bytes().decode("latin-1")
    for r in csv.reader(text.splitlines()):
        if r and re.fullmatch(r"(19|20)\d\d(/\w)?", r[0].strip()):
            yield int(r[0][:4]), [c.replace(",", "").strip() for c in r[1:]]


def definition(year, basis):
    if year <= 1939:
        return "Sentenced prisoners in state and federal prisons and reformatories, felons and misdemeanants (custody)"
    if year <= 1970:
        return "Adult felons serving sentences in state and federal institutions (custody)"
    if basis == "custody":
        return "Prisoners sentenced to more than 1 year (custody)"
    return "Prisoners sentenced to more than 1 year (jurisdiction)"


def main():
    out = {}
    for r in csv.DictReader(open(A / "bjs-prisoners-1925-81-table1.csv", newline="")):
        y = int(r["year"])
        out[(y, r["basis"])] = {"total": int(r["total"]), "rate": r["rate"], "male": r["males"], "female": r["females"],
                                "source": "BJS, Prisoners 1925-81 (NCJ 85861), table 1"}
    for y, c in bjs_rows("p12tar9112f01.csv"):
        rate = out.get((y, "jurisdiction"), {}).get("rate", "")
        out[(y, "jurisdiction")] = {"total": int(c[2]), "rate": rate, "male": "", "female": "",
                                    "source": "BJS, Prisoners in 2012 (NCJ 243920), figure 1" + ("; rate from NCJ 85861" if rate else "")}
    for y, c in bjs_rows("p13t05.csv"):
        if y <= 2012:
            out[(y, "jurisdiction")]["rate"] = c[1]
            out[(y, "jurisdiction")]["source"] += "; rate from Prisoners in 2013 (NCJ 247282), table 5"
    rates = {y: c[1] for y, c in bjs_rows("p23stt05.csv")}
    for y, c in bjs_rows("p23stf01.csv"):
        out[(y, "jurisdiction")] = {"total": int(c[1]), "rate": rates[y], "male": "", "female": "",
                                    "source": "BJS, Prisoners in 2023 (NCJ 310197), figure 1 and table 5"}
    years = sorted({y for y, _ in out})
    assert years == list(range(1925, 2024)), years
    rows = []
    for (y, basis), v in sorted(out.items(), key=lambda kv: (kv[0][0], kv[0][1] != "custody")):
        rows.append([y, basis, definition(y, basis), v["total"], v["rate"], v["male"], v["female"], v["source"]])
    # a sanity check on the stitching: no year-on-year jump over 20% except at known breaks
    prev = None
    for r in rows:
        if prev and r[1] == prev[1] and abs(r[3] / prev[3] - 1) > 0.2:
            raise SystemExit(f"jump {prev[0]}->{r[0]}: {prev[3]} -> {r[3]}")
        prev = r
    with open(ROOT / "data" / "prisoners.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "basis", "definition", "sentenced_prisoners", "imprisonment_rate", "male", "female", "source"])
        w.writerows(rows)
    print(f"{len(rows)} rows, {years[0]}-{years[-1]}")


if __name__ == "__main__":
    main()
