# AI vs normal search: Australia

Does ranking on page 1 of Google, Bing or Brave mean AI assistants will recommend you?

We asked 8 everyday buying questions to three normal search engines (**Google, Bing, Brave**) and four AI answer engines (**Google AI Overview, Perplexity, Claude, ChatGPT**). For every business each AI recommended, we checked whether it appears on page 1 of normal search for the same question.

This repo holds the raw data, the screenshots and the script that produces every number.

> **Status:** all 3 rounds are published. Each question was asked once per engine in each round, so every AI answered each question 3 times.

## Results: all 3 rounds (Dec 2026)

| AI answer engine | Recommended businesses | On page 1 of Google | Bing | Brave | Any of the three |
|---|---:|---:|---:|---:|---:|
| Google AI Overview | 110 | 43% | 26% | 22% | 49% |
| Perplexity | 171 | 28% | 15% | 18% | 36% |
| Claude | 118 | 31% | 19% | 12% | 36% |
| ChatGPT | 99 | 37% | 24% | 26% | 52% |

**Headline:** across Perplexity, Claude and ChatGPT, **59%** of recommended businesses were not on page 1 of Google, Bing *or* Brave.

How that number is calculated:

| Method | Round 1 | Round 2 | Round 3 | All rounds |
|---|---:|---:|---:|---:|
| Equal weight per AI (headline) | 55.9% | 60.3% | 60.0% | **58.8%** |
| Pooled: every business counts once, so Perplexity's longer lists weigh more | 58.6% | 60.9% | 60.6% | 60.1% |
| Equal weight per AI and per question | 57.4% | 61.8% | 62.2% | 60.5% |

We use equal weight per AI so that one AI that lists more businesses doesn't dominate the result.

### Each round

| AI answer engine | Round 1: any of the three | Round 2 | Round 3 |
|---|---:|---:|---:|
| Google AI Overview | 53% (n=38) | 50% (n=34) | 45% (n=38) |
| Perplexity | 31% (n=61) | 38% (n=55) | 38% (n=55) |
| Claude | 44% (n=39) | 32% (n=40) | 33% (n=39) |
| ChatGPT | 58% (n=33) | 48% (n=33) | 48% (n=33) |

### How much the answers change between runs

Same question, same AI, different run. Overlap is the businesses named in both runs divided by the businesses named in either, averaged over every pair of runs.

| AI answer engine | Overlap between runs | Same top pick |
|---|---:|---:|
| Google AI Overview | 61% | 13 of 24 |
| Perplexity | 64% | 13 of 24 |
| Claude | 50% | 10 of 24 |
| ChatGPT | 56% | 14 of 24 |

Rounds 2 and 3 were run on the same day, so they are closer to each other than either is to round 1.

### Short search vs a specific question

Each topic was asked as a short keyword search and as a real sentence with needs and a budget (see [The questions](#the-questions)).

**Specific questions get different businesses.** For the same topic and round, only 13–29% of the businesses an AI named appeared in both its short and its specific answer. Specific answers are also shorter lists.

| AI answer engine | Businesses in both short and specific answers | Avg businesses, short | Avg businesses, specific |
|---|---:|---:|---:|
| Google AI Overview | 25% | 5.1 | 4.1 |
| Perplexity | 29% | 9.1 | 5.2 |
| Claude | 29% | 5.2 | 4.6 |
| ChatGPT | 13% | 5.1 | 3.2 |

**Specific answers rank less, but part of that is how search engines handle long sentences.** A whole sentence typed into Google, Bing or Brave mostly returns articles, forums and comparison sites: only 15% of their organic top-10 results were businesses the AIs recommended for that topic, against 39% for the short searches. Nobody searches the full sentence, so we also checked each business from a specific answer against page 1 of the *short* search for the same topic and round.

| AI answer engine | Short answers: on page 1 of the short search | Specific answers: on page 1 of the sentence search | Specific answers: on page 1 of the short search |
|---|---:|---:|---:|
| Google AI Overview | 66% | 29% | 53% |
| Perplexity | 45% | 19% | 58% |
| Claude | 41% | 31% | 55% |
| ChatGPT | 62% | 34% | 63% |

The fair reading: when someone asks a specific question, about 40–45% of the businesses the AI recommends aren't on page 1 even for the short search on that topic, and the specific answer is mostly a different set of businesses from the short one. Ranking for "cheap car insurance qld" doesn't get a business into the answer for a 30-year-old in Brisbane with a Corolla who wants a low excess.

By topic, share on page 1 of any engine for its own search (all AIs pooled):

| Topic | Short search | Real sentence |
|---|---:|---:|
| Phone plans | 41% | 24% |
| Car insurance | 67% | 33% |
| Hairdresser | 72% | 47% |
| Running shoes | 25% | 0% |

Running shoes is a special case: the AIs recommend shoe brands, while search page 1 is mostly retailers and review sites, so few brands rank in either form.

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
| `data/roundN/observations.csv` | written notes on each answer (round 1) |
| `data/roundN/raw/*.json` | the raw notes each engine's data was coded from |
| `data/roundN/raw/coding.json` | rounds 2–3: the hand-coded business list and top pick for each AI answer |
| `screenshots/roundN/<question>/<engine>_runN.jpg` | full-page screenshot of every answer and results page |

Google AI Overview appears on Google's results page, so its screenshot is `google_runN.jpg`. Round N is run N: round 2 files end `_run2`.

## Reproduce the numbers

```
python analysis/score.py            # all rounds
python analysis/score.py --round 1
python analysis/score.py --round 2
```

No packages needed beyond Python 3.

## Method

- **On page 1:** a business counts as on page 1 of an engine if its own website is in that engine's organic top 10, or it's in that engine's map pack, for the same question. Ads never count. For running shoes the business is the shoe brand.
- **Google:** google.com.au. Round 1: signed out, location set to Brisbane QLD, personalisation off. Rounds 2–3: signed in, with personalised results turned off in the URL (`pws=0`). One AI Overview in rounds 2–3 mentioned the Gold Coast, so Google may have used the account's or connection's location rather than Brisbane.
- **Bing:** bing.com, Australia (location from the connection). Bing's page 1 often had only 2 organic results, so Bing's top 10 continues onto pages 2–3. The screenshot shows page 1.
- **Brave Search:** search.brave.com, signed out, region Australia. Brave runs its own index.
- **Perplexity:** signed-in free account, new session per question. Perplexity said it assumed Australia from the timezone (AEST). In rounds 2–3 sources were read from the answer's Links tab, which sometimes listed fewer sites than the "N sources" count.
- **Claude:** claude.ai (Sonnet 5.5, Medium), incognito chat, web search on. Round 1 needed a person to approve each web-page fetch; in rounds 2–3 the permission mode was Auto. In round 2 Claude answered "hairdresser brisbane cbd" with salon cards and no linked sources, so that answer has businesses but no sources.
- **ChatGPT:** chatgpt.com, signed-in free account, Temporary Chat, personalisation "Unpersonalized", web search on. In rounds 2–3 ChatGPT showed sources as small labels inside the answer (e.g. "Finder +2"). We recorded the named source; the extra sources behind "+2" weren't captured, so ChatGPT's source counts are an undercount.
- **Recommendations** were read from each answer by hand. A business counts if the answer puts it forward as an option. Not counted: insurers named only as CTP providers, businesses the answer says to avoid, phone networks named only as a network, and shops named only as places to buy.
- **Sources** are the websites each AI linked. Google AI Overview shows source names, which were matched to websites by hand.
- **Data collection:** the browser work, screenshots and first-pass coding were done with Claude (Anthropic) driving a browser, then checked by hand.

## Limits

- Each question was asked 3 times per AI. Answers vary between runs (see the consistency table), so treat single-question results with care.
- 8 questions is a small sample.
- Dates: round 1 Google, AI Overview, Perplexity and Claude on 5 Dec 2026, Bing, Brave and ChatGPT on 7 Dec 2026. Rounds 2 and 3: all engines on 7 Dec 2026.
- Bing and Brave results were almost identical between rounds 2 and 3. Bing showed no Copilot answer in rounds 2–3.
- Bing and Brave used the connection's location (Australia), not a Brisbane setting.
- Search engines don't fully agree with each other either: only 39% of the sites in Google's top 10 were also in Bing's top 10. That's why "any of the three" is used as the visibility test.
- The short-search check for specific answers (section 7 of `score.py`) matches websites to organic results and business names to map-pack names automatically. On the short questions it agrees with the hand-checked `on_any_p1` column for 291 of 294 businesses.
- Bing and Brave sometimes showed their own AI answer box. These were noted in `observations.csv` but not scored.

## Licence

Data and screenshots: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may reuse them with credit. Code: MIT.
Screenshots show third-party search and AI products and are included as research evidence.
