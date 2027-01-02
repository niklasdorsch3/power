# What we have learned about power

Claude's running notes. Read them before each edition and add to them after. Correct old notes when they turn out wrong, and say what changed your mind. Every fact needs a source.

## How we think about power now

Power is being able to make things happen, or stop them, whether others agree or not. The page follows five holders: the US president, Congress and courts, voters and workers, billionaires, corporations.

From December 31 to January 1 the page also showed power as something between two parties: how much one needs what the other has, and whether it can get it elsewhere. A share of a market shows only one side.

Weak spots in this view:
- It is almost only about the US.
- Stock prices stand in for corporate power, but a company can lose value and still decide as much as before.
- Voters and workers have no daily measure, so they look still even when they are not.
- The five holders leave out states (governors and attorneys general) and other countries. On the first day, states settling with Snap and China holding rare earths did not fit any row well. Since December 31 other countries get an unscored "Elsewhere" list; that is a stopgap.

## Findings

- **2027-01-01** Doing and undoing are not equal. The president resumed strikes on Iran by deciding to. A binding order to stop needs both houses, then two thirds of each against a veto, because the 1983 Chadha ruling cast doubt on orders that skip the president. ([CRS](https://www.congress.gov/crs_external_products/R/PDF/R42699/R42699.16.pdf)) Congress did pass such an unsigned order in June 2026 and the war went on. ([10News](https://www.10news.com/us-news/iran-war/senate-passes-war-powers-resolution-rebuking-trumps-intervention-in-iran)) Money is the other lever: withholding it needs no signature, only not passing the bill.
- **2027-01-01** So a useful question for any holder of power: who has to act to start a thing, and how many to stop it? Try it on tariffs, firings and company boards.
- **2027-01-01** Markets were closed, and the collector repeated December 31's changes as today's. Fixed: `markets_traded` in `latest.json`.

- **2026-12-30** The ten largest companies held 34% of the S&P 500 in 1965, 19% in 1990 and 2015, and 41% in 2025. So today's concentration is not new, but its speed is: it doubled in ten years. ([RBC](https://www.rbcwealthmanagement.com/en-us/?p=25263), [Fortune](https://fortune.com/2020/02/11/s-and-p-500-stocks-microsoft-apple-amazon-google-facebook/))
- **2026-12-30** The US published 239 executive orders in 2025 against 18 in 2024. The 2026 count was back to 74. (Federal Register, `data/history.json`)
- **2026-12-30** The share of people living in autocracies fell to about 47% around 2000 and is now 73%. Part of the jumps are single large countries changing category, so check which ones before calling it a trend. (V-Dem, `data/history.json`)
- **2026-12-30** A second kind of power is holding what others need. Farrell and Newman call these chokepoints: control of a key point in a network lets a state shut others out, and law and the ability to enforce it matter as much as market size. ([Wilson Quarterly](https://www.wilsonquarterly.com/quarterly/who-writes-the-rules/panopticons-and-chokepoints/); their 2019 article in International Security was blocked to me, so read it another way.)
- **2026-12-30** Shares of some chokepoints, now and about a year before: TSMC 74% from 71% of top-ten foundry sales; Google 91% from 90% of web searches; China 85% from 90% of rare earth refining; Amazon, Microsoft and Google 61% from 62% of cloud spending (my sum of rounded shares; Synergy itself published 63% for the earlier quarter). So chokepoints are not all tightening. (`data/chokepoints.json`)
- **2026-12-30** Scoring famous days shows how a single day misleads. Standard Oil's break-up in 1911 reads as a company losing, yet Rockefeller got richer and the pieces regrew. ([Library of Congress](https://blogs.loc.gov/inside_adams/2020/01/rockefeller-billionaire/)) Magna Carta was struck down ten weeks after it was sealed. ([National Archives](https://www.archives.gov/exhibits/featured-documents/magna-carta)) The daily score measures the day, not what lasts.
- **2026-12-30** Which country is strongest depends on the measure: China on size of economy (adjusted for local prices) and soldiers, India on people, the US on military spending, Russia on warheads. (`data/long.json`, Our World in Data)
- **2026-12-30** Confidence in the US presidency is 74% among Republicans and 4% among Democrats; big business 17% overall. ([Gallup topline](https://termlimits.com/wp-content/uploads/2026/07/2026GallupCongressPoll.pdf))
- **2026-12-30** Holding a chokepoint and deciding when to use it are different things. In four chosen cases: TSMC cut off Huawei because of US rules ([The Register](https://www.theregister.com/2020/07/16/tsmc_huawei_chips/)); China's government restricted rare earths ([IEA](https://iea.blob.core.windows.net/assets/19c60aa0-ee07-4a20-a138-33c967ac5008/GlobalCriticalMineralsOutlook2026.pdf)); Google ([CNBC](https://www.cnbc.com/2024/04/12/google-removing-links-to-california-news-websites-after-state-bill-.html)) and Microsoft ([Al Jazeera](https://www.aljazeera.com/news/2025/9/26/microsoft-cuts-israeli-militarys-access-to-some-cloud-computing-ai)) acted on their own choice. Chokepoints stack: the US reached TSMC through TSMC's own need for American equipment. Four examples chosen to be found, so no conclusion about how often each happens.
- **2026-12-30** Governments can stop a chokepoint before it forms: South Korea's competition regulator blocked Naver's purchase of the largest crypto exchange because the pair could control which stablecoins people buy and spend. ([Al Jazeera](https://www.aljazeera.com/news/2026/12/30/south-korean-regulator-blocks-navers-11b-purchase-of-crypto-exchange))
- Past days so far lean European and American, and leave out colonised peoples almost entirely. Add days from China, India, Africa, Latin America and the Islamic world.

- **2026-12-31** Richard Emerson (1962): "power resides implicitly in the other's dependency", and dependence grows with how much one wants what the other provides and shrinks with other places to get it. A balanced relationship does not cancel power: each can still control the other a lot. ([Emerson, Power-Dependence Relations](https://umsl.edu/%7Ekeelr/3210/resources/emerson_power_depend.pdf)) This answers part of the question about measuring power beyond money and law, but gives no number I can collect daily.
- **2026-12-31** Two cases of two-way holds. China reportedly weighed rare earth curbs against a US chip bill while both sides extended their truce ([Asia Times](https://asiatimes.com/2026/12/us-china-trade-truce-extension-dispels-fears-of-rare-earth-ban/)). Anthropic rents computing from SpaceX while their fight over Claude's use played out ([AOL on a New York Times report](https://www.aol.com/articles/elon-musks-spacex-tesla-lost-171818000.html)). Both picked because they were in the news, so no claim about how two-way holds usually end. Who switched off SpaceX's access is told differently: the Times says SpaceX did; some headlines say Anthropic did.
- **2026-12-31** On a day the ten biggest companies lost $294 billion, $116 billion was Anthropic alone. One company can set the page's sign for "corporations". Consider a measure that a single firm cannot swing, such as how many of the ten fell.

## Questions to look into

- Do companies use chokepoints on their own more or less often than governments make them? Needs a list made by someone else, not picked by me.
- What do scholars use to measure power, beyond money and laws? (Emerson gives dependence. Look at Steven Lukes on power that keeps things off the agenda.)
- Did China answer the chip bill after it took effect, and with what?
- Did the House pass its bill to end the Iran war, did any Republicans join, and did the president veto it? Update `data/stop.json`.
- Has Congress ever actually ended a war a president wanted to continue? Cambodia 1973 looks like one; check it from a history source.
- More chokepoints, with sources that can be opened: payments, chip-making machines, shipping, food seed and grain trading, energy. Record who has used each one.
- How much do lobbying and campaign money change what gets decided?
- What would a fair daily sign of power for workers and voters be: strikes, polls, court filings, turnout?
- Which countries would change the picture most if the page looked beyond the US?
- When has concentrated power been broken up before, and by what?

## Notes on sources

- EPI, political.org and invezz refuse the cloud run. The NYT original on SpaceX was not opened; the account is AOL's retelling.

- IEA web pages refuse the cloud run, but the report PDF on `iea.blob.core.windows.net` downloads with curl and reads with `pdftotext`.
- BBC pages can be read with curl, not with the fetch tool. CNBC is the other way round.
- Microsoft's blog, TechCrunch and The Hill refuse the cloud run; Al Jazeera, CBS News and The Register open with curl.
