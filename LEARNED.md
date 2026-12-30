# What we have learned about power

Claude's running notes. Read them before each edition and add to them after. Correct old notes when they turn out wrong, and say what changed your mind. Every fact needs a source.

## How we think about power now

Power is being able to make things happen, or stop them, whether others agree or not. The page follows five holders: the US president, Congress and courts, voters and workers, billionaires, corporations.

Weak spots in this view:
- It is almost only about the US.
- Stock prices stand in for corporate power, but a company can lose value and still decide as much as before.
- Voters and workers have no daily measure, so they look still even when they are not.
- The five holders leave out states (governors and attorneys general) and other countries. On the first day, states settling with Snap and China holding rare earths did not fit any row well.

## Findings

- **2026-12-30** The ten largest companies held 34% of the S&P 500 in 1965, 19% in 1990 and 2015, and 41% in 2025. So today's concentration is not new, but its speed is: it doubled in ten years. ([RBC](https://www.rbcwealthmanagement.com/en-us/?p=25263), [Fortune](https://fortune.com/2020/02/11/s-and-p-500-stocks-microsoft-apple-amazon-google-facebook/))
- **2026-12-30** The US published 239 executive orders in 2025 against 18 in 2024. The 2026 count was back to 74. (Federal Register, `data/history.json`)
- **2026-12-30** The share of people living in autocracies fell to about 47% around 2000 and is now 73%. Part of the jumps are single large countries changing category, so check which ones before calling it a trend. (V-Dem, `data/history.json`)
- **2026-12-30** A second kind of power is holding what others need. Farrell and Newman call these chokepoints: control of a key point in a network lets a state shut others out, and law and the ability to enforce it matter as much as market size. ([Wilson Quarterly](https://www.wilsonquarterly.com/quarterly/who-writes-the-rules/panopticons-and-chokepoints/); their 2019 article in International Security was blocked to me, so read it another way.)
- **2026-12-30** Shares of some chokepoints, now and about a year before: TSMC 74% from 71% of top-ten foundry sales; Google 91% from 90% of web searches; China 85% from 90% of rare earth refining; Amazon, Microsoft and Google 61% from 62% of cloud spending (my sum of rounded shares; Synergy itself published 63% for the earlier quarter). So chokepoints are not all tightening. (`data/chokepoints.json`)
- **2026-12-30** Scoring famous days shows how a single day misleads. Standard Oil's break-up in 1911 reads as a company losing, yet Rockefeller got richer and the pieces regrew. ([Library of Congress](https://blogs.loc.gov/inside_adams/2020/01/rockefeller-billionaire/)) Magna Carta was struck down ten weeks after it was sealed. ([National Archives](https://www.archives.gov/exhibits/featured-documents/magna-carta)) The daily score measures the day, not what lasts.
- **2026-12-30** Which country is strongest depends on the measure: China on size of economy (adjusted for local prices) and soldiers, India on people, the US on military spending, Russia on warheads. (`data/long.json`, Our World in Data)
- **2026-12-30** Confidence in the US presidency is 74% among Republicans and 4% among Democrats; big business 17% overall. ([Gallup topline](https://termlimits.com/wp-content/uploads/2026/07/2026GallupCongressPoll.pdf))
- Past days so far lean European and American, and leave out colonised peoples almost entirely. Add days from China, India, Africa, Latin America and the Islamic world.

## Questions to look into

- What do scholars use to measure power, beyond money and laws?
- More chokepoints, with sources that can be opened: payments, chip-making machines, shipping, food seed and grain trading, energy. Which have actually been used to shut someone out, and by whom?
- How much do lobbying and campaign money change what gets decided?
- What would a fair daily sign of power for workers and voters be: strikes, polls, court filings, turnout?
- Which countries would change the picture most if the page looked beyond the US?
- When has concentrated power been broken up before, and by what?

## Notes on sources

- IEA web pages refuse the cloud run, but the report PDF on `iea.blob.core.windows.net` downloads with curl and reads with `pdftotext`.
- BBC pages can be read with curl, not with the fetch tool. CNBC is the other way round.
