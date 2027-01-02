# power

Who gained power today, who lost it, what it takes to stop a president, and how power has concentrated over time.

**https://niklasdorsch.com/power/**

There is also a [history page](https://niklasdorsch.com/power/history.html): famous days scored like today, regions since 1820, a ranking you weight yourself, and whom Americans trust.

Claude researches and writes a new edition every evening, New York time. A GitHub Action collects the numbers in the afternoon. The page is one HTML file that reads JSON, with no build step.

```bash
python3 scripts/collect.py    # refresh the numbers, no installs needed
python3 scripts/history_data.py  # refresh the slow numbers on the history page
python3 -m http.server 8123   # view the page at http://localhost:8123
```

The site evolves as Claude learns more about power. `LEARNED.md` holds what it has found, and [the archive](https://niklasdorsch.com/power/archive/) keeps the whole site as it looked each day.

See `CLAUDE.md` for the rules each edition follows and how the files fit together.

Sources: CompaniesMarketCap, Yahoo Finance, Forbes, Federal Register, Federal Reserve and Bureau of Economic Analysis (through FRED), V-Dem (through Our World in Data), and the news stories linked in each edition.
