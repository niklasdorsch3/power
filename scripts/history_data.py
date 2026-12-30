#!/usr/bin/env python3
"""Fetch the slow numbers behind history.html into data/long.json. Run now and then, not daily."""
import csv, io, json, urllib.request
from datetime import date
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "data" / "long.json"


def rows(slug):
    request = urllib.request.Request(f"https://ourworldindata.org/grapher/{slug}.csv",
                                     headers={"User-Agent": "Mozilla/5.0 (compatible; power-page)"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return list(csv.DictReader(io.StringIO(response.read().decode())))


def latest(slug, column):
    """The newest year, for countries only."""
    data = [r for r in rows(slug) if len(r["Code"]) == 3 and r[column]]
    year = max(int(r["Year"]) for r in data)
    return year, {r["Entity"]: float(r[column]) for r in data if int(r["Year"]) == year}


def main():
    regions = {}
    for r in rows("gdp-maddison-project-database"):
        if r["Entity"].endswith("(Maddison)") and r["GDP"]:
            regions.setdefault(int(r["Year"]), {})[r["Entity"][:-11]] = float(r["GDP"])
    full = {y: v for y, v in sorted(regions.items()) if len(v) == 8}
    shares = {name: [[y, round(100 * v[name] / sum(v.values()), 1)] for y, v in full.items()]
              for name in next(iter(full.values()))}

    countries, metrics = {}, []
    for key, label, slug, column in [
            ("economy", "Money: economy, adjusted for local prices", "gdp-worldbank", "GDP"),
            ("people", "People", "population", "Population"),
            ("spending", "Military spending", "military-spending-sipri", "Military expenditure"),
            ("soldiers", "Soldiers", "military-personnel", "Military personnel"),
            ("warheads", "Nuclear warheads", "nuclear-warhead-stockpiles", "Number of nuclear warheads")]:
        year, values = latest(slug, column)
        total = sum(values.values())
        metrics.append({"key": key, "label": label, "year": year,
                        "url": f"https://ourworldindata.org/grapher/{slug}"})
        for name, value in values.items():
            if value:
                countries.setdefault(name, {})[key] = round(100 * value / total, 3)

    trust = [[int(r["Year"]), round(float(r["Trust in US government"]), 1)]
             for r in rows("public-trust-in-government")]
    OUT.write_text(json.dumps({"fetched": date.today().isoformat(), "regions": shares, "metrics": metrics,
                               "countries": countries, "trust": trust}, separators=(",", ":")) + "\n")
    print(len(full), "years,", len(countries), "countries")


if __name__ == "__main__":
    main()
