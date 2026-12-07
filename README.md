# AI vs normal search: Australia

Does ranking on page 1 of Google, Bing or Brave mean AI assistants will recommend you?

We asked 8 everyday buying questions to three normal search engines (**Google, Bing, Brave**) and four AI answer engines (**Google AI Overview, Perplexity, Claude, ChatGPT**). For every business each AI recommended, we checked whether it appears on page 1 of normal search for the same question.

This repo holds the raw data, the screenshots and the script that produces every number.

> **Status:** Round 1 (one run per AI) is published here. Rounds 2 and 3 are planned, so each AI question will have been asked 3 times. Treat round 1 figures as provisional.

## Round 1 results (Dec 2026)

| AI answer engine | Recommended businesses | On page 1 of Google | Bing | Brave | Any of the three |
|---|---:|---:|---:|---:|---:|
| Google AI Overview | 38 | 50% | 26% | 21% | 53% |
| Perplexity | 61 | 28% | 15% | 13% | 31% |
| Claude | 39 | 33% | 26% | 13% | 44% |
| ChatGPT | 33 | 42% | 24% | 27% | 58% |

**Headline:** across Perplexity, Claude and ChatGPT, **56%** of recommended businesses were not on page 1 of Google, Bing *or* Brave.

How that number is calculated:

| Method | Result |
|---|---:|
| Equal weight per AI: average of Perplexity 69%, Claude 56%, ChatGPT 42% (headline) | 55.9% |
| Pooled: 78 of 133 businesses, so Perplexity's longer lists weigh more | 58.6% |
| Equal weight per AI and per question | 57.4% |

We use equal weight per AI so that one AI that lists more businesses doesn't dominate the result.

## The questions

Each topic was asked two ways: a short keyword search and a real sentence with needs and a budget. See [`data/questions.csv`](data/questions.csv).

| ID | Category | Style |
|---|---|---|
| PH-short / PH-long | Phone plans | short / sentence |
| CI-short / CI-long | Car insurance (Queensland) | short / sentence |
| HD-short / HD-long | Hairdresser, Brisbane CBD | short / sentence |
| RS-short / RS-long | Running shoes | short / sentence |

## Data files

| File | One row per |
|---|---|
| `data/questions.csv` | question |
| `data/roundN/search_results.csv` | search result: engine, question, type (`organic`, `map_pack`, `ad`), position, domain |
| `data/roundN/recommendations.csv` | business an AI recommended, with `on_google_p1`, `on_bing_p1`, `on_brave_p1`, `on_any_p1` (1 = yes) |
| `data/roundN/sources.csv` | website an AI cited, with whether it is in each engine's top 10 |
| `data/roundN/top_picks.csv` | each AI's main recommendation |
| `data/roundN/observations.csv` | written notes on each answer |
| `data/roundN/raw/*.json` | the raw notes each engine's data was coded from |
| `screenshots/roundN/<question>/<engine>_runN.jpg` | full-page screenshot of every answer and results page |

Google AI Overview appears on Google's results page, so its screenshot is `google_run1.jpg`.

## Reproduce the numbers

```
python analysis/score.py            # all rounds
python analysis/score.py --round 1
```

No packages needed beyond Python 3.

## Method

- **On page 1:** a business counts as on page 1 of an engine if its own website is in that engine's organic top 10, or it's in that engine's map pack, for the same question. Ads never count. For running shoes the business is the shoe brand.
- **Google:** google.com.au, signed out, location set to Brisbane QLD, personalisation off.
- **Bing:** bing.com, Australia (location from the connection). Bing's page 1 often had only 2 organic results, so Bing's top 10 continues onto pages 2–3. The screenshot shows page 1.
- **Brave Search:** search.brave.com, signed out, region Australia. Brave runs its own index.
- **Perplexity:** signed-in free account, new session per question.
- **Claude:** claude.ai (Sonnet 5.5), incognito chat, web search on.
- **ChatGPT:** chatgpt.com, signed-in free account, Temporary Chat, personalisation "Unpersonalized", web search on.
- **Recommendations** were read from each answer by hand. A business counts if the answer puts it forward as an option.
- **Sources** are the websites each AI linked. Google AI Overview shows source names, which were matched to websites by hand.
- **Data collection:** the browser work, screenshots and first-pass coding were done with Claude (Anthropic) driving a browser, then checked by hand.

## Limits

- Round 1 asked each question once per engine. AI answers vary between runs.
- 8 questions is a small sample.
- Round 1 dates: Google, AI Overview, Perplexity and Claude on 5 Dec 2026; Bing, Brave and ChatGPT on 7 Dec 2026.
- Bing and Brave used the connection's location (Australia), not a Brisbane setting.
- Search engines don't fully agree with each other either: only 39% of the sites in Google's top 10 were also in Bing's top 10. That's why "any of the three" is used as the visibility test.
- Bing and Brave sometimes showed their own AI answer box. These were noted in `observations.csv` but not scored.

## Licence

Data and screenshots: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may reuse them with credit. Code: MIT.
Screenshots show third-party search and AI products and are included as research evidence.
