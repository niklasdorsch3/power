#!/usr/bin/env python3
"""Collect the numbers behind the power page. Standard library only.

Writes data/latest.json (today), data/daily.csv (one row per day) and
data/history.json (the long view). A source that fails keeps its previous
value and is listed under "failed", so one broken site never stops the rest.
"""
import csv, io, json, subprocess, sys, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

DATA = Path(__file__).resolve().parent.parent / "data"
AGENT = "Mozilla/5.0 (compatible; power-page)"


def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with urllib.request.urlopen(request, timeout=25) as response:
        return response.read().decode("utf-8", "replace")


def load(name):
    path = DATA / name
    return json.loads(path.read_text()) if path.exists() else {}


def quote(symbol):
    """Latest price and the previous close, from Yahoo Finance."""
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(symbol)}?range=1d&interval=1d"
    meta = json.loads(get(url))["chart"]["result"][0]["meta"]
    price, previous = meta["regularMarketPrice"], meta["chartPreviousClose"]
    return {"price": price, "previous": previous, "change_pct": round(100 * (price / previous - 1), 2),
            "as_of": datetime.fromtimestamp(meta["regularMarketTime"], timezone.utc).isoformat()}


# ---- today -----------------------------------------------------------------

def companies():
    """The ten most valuable listed companies, against all listed companies."""
    rows = [r for r in csv.DictReader(io.StringIO(get("https://companiesmarketcap.com/?download=csv")))
            if float(r["marketcap"] or 0) > 0]
    if len(rows) < 5000:
        raise ValueError(f"only {len(rows)} companies")
    rows.sort(key=lambda r: -float(r["marketcap"]))
    total = sum(float(r["marketcap"]) for r in rows)
    top = [{"name": r["Name"], "symbol": r["Symbol"], "value_bn": round(float(r["marketcap"]) / 1e9, 1),
            "country": r["country"]} for r in rows[:10]]
    with ThreadPoolExecutor(10) as pool:
        for company, result in zip(top, pool.map(lambda c: attempt(quote, c["symbol"]), top)):
            change = result.get("change_pct")
            company["change_pct"] = change
            company["change_bn"] = None if change is None else round(
                company["value_bn"] * (1 - 1 / (1 + change / 100)), 1)
    value = sum(c["value_bn"] for c in top)
    priced = [c for c in top if c["change_bn"] is not None]
    change = sum(c["change_bn"] for c in priced)
    before = sum(c["value_bn"] for c in priced) - change
    return {"top10_value_bn": round(value, 1), "all_value_bn": round(total / 1e9, 1),
            "top10_share_pct": round(100 * value * 1e9 / total, 2), "count": len(rows),
            "top10_change_bn": round(change, 1) if priced else None,
            "top10_change_pct": round(100 * change / before, 2) if priced else None,
            "priced": len(priced), "top10": top}


def billionaires():
    """Everyone on the Forbes real-time list, now against the previous close."""
    people = json.loads(get("https://www.forbes.com/forbesapi/person/rtb/0/position/true.json"
                            "?limit=5000&fields=personName,finalWorth,estWorthPrev,rank,timestamp"
                            ))["personList"]["personsLists"]
    if len(people) < 1000:
        raise ValueError(f"only {len(people)} billionaires")
    people.sort(key=lambda p: -p["finalWorth"])
    change = lambda group: sum(p["finalWorth"] - (p.get("estWorthPrev") or p["finalWorth"]) for p in group)
    bn = lambda millions: round(millions / 1000, 1)
    return {"count": len(people), "total_bn": bn(sum(p["finalWorth"] for p in people)),
            "change_bn": bn(change(people)),
            "top10_bn": bn(sum(p["finalWorth"] for p in people[:10])), "top10_change_bn": bn(change(people[:10])),
            "top10": [{"name": p["personName"], "worth_bn": bn(p["finalWorth"]), "change_bn": bn(change([p]))}
                      for p in people[:10]]}


def register(query):
    return json.loads(get("https://www.federalregister.gov/api/v1/documents" + query))


def president():
    fields = "".join(f"&fields[]={f}" for f in ("title", "signing_date", "publication_date", "subtype", "html_url"))
    recent = register(f".json?per_page=12&order=newest&conditions[type][]=PRESDOCU{fields}")["results"]
    this_year = datetime.now(ZoneInfo("America/New_York")).year
    return {"orders_this_year": dict(yearly_orders()).get(this_year, 0), "recent_documents": recent}


# ---- the long view -----------------------------------------------------------

def yearly_orders():
    data = register("/facets/yearly?conditions[type][]=PRESDOCU"
                    "&conditions[presidential_document_type][]=executive_order")
    # A new year with nothing published yet would draw as a collapse, so leave it out.
    return sorted([int(v["name"]), v["count"]] for v in data.values() if v["count"])


def fred(series):
    # FRED never answers Python's own client, but does answer curl.
    text = subprocess.run(["curl", "-sSf", "-m", "20", f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"],
                          capture_output=True, text=True, check=True).stdout
    rows = list(csv.reader(io.StringIO(text)))[1:]
    # Quarterly dates become fractions of a year, so they can sit on a number line.
    return [[int(d[:4]) + (int(d[5:7]) - 1) / 12, round(float(v), 2)] for d, v in rows if v not in ("", ".")]


def autocracies():
    rows = csv.DictReader(io.StringIO(get("https://ourworldindata.org/grapher/people-living-in-democracies-autocracies.csv"
                                          "?csvType=filtered&time=earliest..latest&country=OWID_WRL")))
    points = []
    for r in rows:
        if r["Code"] != "OWID_WRL" or int(r["Year"]) < 1900:
            continue
        kinds = {k: float(v or 0) for k, v in r.items() if k not in ("Entity", "Code", "Year")}
        points.append([int(r["Year"]), round(100 * sum(v for k, v in kinds.items() if "autocracies" in k) / sum(kinds.values()), 1)])
    if len(points) < 50:
        raise ValueError("too few years")
    return sorted(points)


# ---- run ---------------------------------------------------------------------

def attempt(function, *args):
    try:
        return function(*args)
    except Exception as error:  # any source may break in its own way
        return {"error": f"{type(error).__name__}: {error}"[:200]}


def main():
    now = datetime.now(timezone.utc)
    day = now.astimezone(ZoneInfo("America/New_York")).date().isoformat()
    jobs = {
        ("latest", "companies"): (companies,), ("latest", "billionaires"): (billionaires,),
        ("latest", "president"): (president,), ("latest", "sp500"): (quote, "^GSPC"),
        ("latest", "world_stocks"): (quote, "VT"),
        ("history", "executive_orders"): (yearly_orders,), ("history", "autocracies"): (autocracies,),
        ("history", "top1_wealth"): (fred, "WFRBST01134"), ("history", "bottom50_wealth"): (fred, "WFRBSB50215"),
        ("history", "wages_share"): (fred, "W270RE1A156NBEA"),
    }
    with ThreadPoolExecutor(len(jobs)) as pool:
        futures = {key: pool.submit(attempt, *job) for key, job in jobs.items()}
        results = {key: future.result() for key, future in futures.items()}

    out, failed = {"latest": load("latest.json"), "history": load("history.json")}, {}
    for (file, name), result in results.items():
        if isinstance(result, dict) and "error" in result:
            failed[name] = result["error"]
        else:
            out[file][name] = result
    out["latest"].update(date=day, collected_at=now.isoformat(timespec="seconds"), failed=failed)
    DATA.mkdir(exist_ok=True)
    for file, content in out.items():
        (DATA / f"{file}.json").write_text(json.dumps(content, indent=1, ensure_ascii=False) + "\n")

    latest = out["latest"]
    # On a holiday or weekend the quotes repeat the last trading day. Don't record that change twice.
    as_of = latest.get("sp500", {}).get("as_of")
    traded = bool(as_of) and datetime.fromisoformat(as_of).astimezone(ZoneInfo("America/New_York")).date().isoformat() == day
    latest["markets_traded"] = traded
    (DATA / "latest.json").write_text(json.dumps(latest, indent=1, ensure_ascii=False) + "\n")
    columns = {"date": day}
    for source, names in {"companies": ("top10_value_bn", "all_value_bn", "top10_share_pct", "top10_change_bn"),
                          "billionaires": ("total_bn", "change_bn", "count"),
                          "president": ("orders_this_year",), "sp500": ("change_pct",),
                          "world_stocks": ("change_pct",)}.items():
        for name in names:
            stale = source in failed or ("change" in name and not traded)
            columns[f"{source}_{name}"] = "" if stale else latest.get(source, {}).get(name, "")
    path = DATA / "daily.csv"
    rows = [r for r in csv.DictReader(path.open())] if path.exists() else []
    rows = [r for r in rows if r["date"] != day] + [columns]
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, list(columns), restval="", extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(sorted(rows, key=lambda r: r["date"]))

    for name, error in failed.items():
        print(f"FAILED {name}: {error}", file=sys.stderr)
    print(f"{day}: {len(jobs) - len(failed)} of {len(jobs)} sources")
    return 1 if len(failed) == len(jobs) else 0


if __name__ == "__main__":
    sys.exit(main())
