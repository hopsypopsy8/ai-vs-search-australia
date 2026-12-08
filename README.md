# Ranking in search doesn't mean AI will recommend you

AEO vs SEO study · Australia · December 2026

Ask ChatGPT which phone plan to get and it names a few businesses for you. We wanted to know if those are the same businesses that rank on page 1 of Google, Bing and Brave. Mostly, they aren't.

**59%** of the businesses Perplexity, Claude and ChatGPT recommended were not on page 1 of Google, Bing *or* Brave for the same question.

**Read the full report: [hopsysv.com/field-notes/ai-recommended-businesses-vs-google-australia](https://hopsysv.com/field-notes/ai-recommended-businesses-vs-google-australia)**

This repo holds the raw data, the screenshots and the script that recalculates every number in the report.

## How we get 59%

Each business an AI recommended was checked against page 1 of all three search engines. It counted as visible if its website was in the top 10 or it was in the map pack on any of them.

| AI answer engine | On page 1 | Not on page 1 |
|---|---:|---:|
| Perplexity | 36% | **64%** |
| Claude | 36% | **64%** |
| ChatGPT | 52% | **48%** |
| Average of the three | 41% | **59%** |

Each AI counts equally, so Perplexity's longer lists don't dominate. Other ways of counting give similar results:

| Method | Round 1 | Round 2 | Round 3 | All rounds |
|---|---:|---:|---:|---:|
| Equal weight per AI (headline) | 55.9% | 60.3% | 60.0% | **58.8%** |
| Pooled: every business counts once | 58.6% | 60.9% | 60.6% | 60.1% |
| Equal weight per AI and per question | 57.4% | 61.8% | 62.2% | 60.5% |

## Visibility by search engine

Share of the businesses each AI recommended that were on page 1 (top 10 or map pack) of each search engine, for the same question. All 3 rounds.

| AI answer engine | Google | Bing | Brave | Any of the three | Businesses |
|---|---:|---:|---:|---:|---:|
| Google AI Overview | 43% | 26% | 22% | **49%** | 110 |
| Perplexity | 28% | 15% | 18% | **36%** | 171 |
| Claude | 31% | 19% | 12% | **36%** | 118 |
| ChatGPT | 37% | 24% | 26% | **52%** | 99 |

Google's AI Overview matches search most closely. It sits on Google's own results page, and 43% of its picks were on Google's page 1. We left it out of the headline figure because people don't go to it separately to ask a question.

Perplexity, Claude and ChatGPT match search much less. Even when a business only had to appear on one of the three engines, most of Perplexity's and Claude's picks weren't there.

Search engines don't agree with each other either: only 39% of the sites in Google's top 10 were in Bing's top 10, and 36% in Brave's. That's why "any of the three" is the visibility test.

By round, share on page 1 of any engine:

| AI answer engine | Round 1 | Round 2 | Round 3 |
|---|---:|---:|---:|
| Google AI Overview | 53% (n=38) | 50% (n=34) | 45% (n=38) |
| Perplexity | 31% (n=61) | 38% (n=55) | 38% (n=55) |
| Claude | 44% (n=39) | 32% (n=40) | 33% (n=39) |
| ChatGPT | 58% (n=33) | 48% (n=33) | 48% (n=33) |

## AI does the comparing for you

On a search engine you type a few words, such as `cheap car insurance qld`, get ten links (mostly comparison sites and ads), open several tabs and make the shortlist yourself. Ranking on page 1 is what gets a business into that comparison.

With an AI you describe your situation: *"I'm 30, live in Brisbane, drive a 2019 Corolla, park on the street and want a low excess. Which insurer?"* The AI searches and reads the same kinds of pages, applies your details and names three to five businesses, usually with a top pick. The AI writes the shortlist, and a business that isn't on it doesn't get looked at.

The AIs read many of the pages that search ranks: 52 to 67% of the sites they used were in a search engine's top 10. The businesses they picked from those pages often didn't rank themselves, and the gap grew when the question had more detail in it.

## Specific questions get a different list of businesses

Each topic was asked two ways: a short keyword search and a real sentence with needs and a budget (see [The questions](#the-questions)). For the same topic, only 13 to 29% of the businesses appeared in both answers.

A whole sentence typed into Google, Bing or Brave mostly returns articles, forums and comparison sites: only 15% of their top-10 results were businesses the AIs recommended for that topic, against 39% for the short searches. People don't search the full sentence, so the last column checks each business from a specific answer against page 1 of the *short* search on the same topic and round. We think that's the fairer test.

| AI answer engine | In both short and specific answers | Avg businesses, short | Avg businesses, specific | Short answers on short-search page 1 | Specific answers on sentence-search page 1 | Specific answers on short-search page 1 |
|---|---:|---:|---:|---:|---:|---:|
| Google AI Overview | 25% | 5.1 | 4.1 | 66% | 29% | **53%** |
| Perplexity | 29% | 9.1 | 5.2 | 45% | 19% | **58%** |
| Claude | 29% | 5.2 | 4.6 | 41% | 31% | **55%** |
| ChatGPT | 13% | 5.1 | 3.2 | 62% | 34% | **63%** |

**37 to 47% of the businesses AI recommends for a specific question aren't on page 1 even for the short search.** Ranking for "cheap car insurance qld" doesn't get you into the answer for a 30-year-old in Brisbane who wants a low excess.

### By topic

Share of recommended businesses on page 1 of any engine for their own search, all four AIs together.

| Topic | Short search | Real sentence |
|---|---:|---:|
| Phone plans | 41% | 24% |
| Car insurance | 67% | 33% |
| Hairdresser, Brisbane CBD | 72% | 47% |
| Running shoes | 25% | 0% |

Running shoes look different because the AIs recommend shoe brands, but search page 1 is mostly retailers and review sites. Few brands rank for either version of the question, which pulls every average down.

## What we found

- **Half of the AI top picks can't be found on page 1 at all.** 48 of the 96 top picks (8 questions × 4 AIs × 3 rounds) weren't on page 1 of any of the three engines. ChatGPT picked Moose Mobile for "cheap phone plan" in all three rounds, and it was never on page 1. For the Telstra-network phone plan question, 11 of the 12 top picks weren't on page 1.
- **Google's AI follows Google much more than Bing or Brave.** 43% of the businesses it named were on Google's page 1, but only 26% on Bing's and 22% on Brave's.
- **AI answers change from run to run.** When we asked the same question again, about half to two-thirds of the businesses stayed the same, and the top pick changed about half the time.
- **Local search is the closest match.** For "hairdresser brisbane cbd", ChatGPT picked Elysium Hair and Claude picked Co and Pace in all three rounds, and both were in the map pack. Perplexity's picks were salons the engines mostly didn't show.
- **Search pages are full of ads and comparison sites.** Bing's first page often had only 2 organic results. Comparison sites took most top 10 places for phone plans and car insurance on all three engines.

### Top picks in each round

Each AI's main recommendation in each of the 3 rounds, and whether that business was on page 1 of any of the three search engines in that round. The #1 search results shown are from round 1. Full data: `data/roundN/top_picks.csv`.

| Question | Google #1 | Bing #1 | Brave #1 | Google AI Overview | Perplexity | Claude | ChatGPT |
|---|---|---|---|---|---|---|---|
| Phone plans (short search) | Canstar (comparison site) | Finder (comparison site) | Canstar (comparison site) | Kogan Mobile (runs 1 & 2 · on page 1); Kogan Mobile (run 3 · not on page 1) | Cmobile (all 3 runs · on page 1) | TPG (run 1 · on page 1); Boost Mobile (run 2 · on page 1); SpinTel (run 3 · not on page 1) | Moose Mobile (all 3 runs · not on page 1) |
| Phone plans (real sentence) | Canstar (comparison site) | Finder (comparison site) | Finder (comparison site) | Tangerine (runs 1 & 2 · not on page 1); ALDI Mobile (run 3 · not on page 1) | ALDI Mobile (run 1 · not on page 1); Belong (runs 2 & 3 · not on page 1) | Tangerine (run 1 · not on page 1); Belong (runs 2 & 3 · not on page 1) | Belong (run 1 · on page 1); ALDI Mobile (run 2 · not on page 1); Belong (run 3 · not on page 1) |
| Car insurance (short search) | RACQ (insurer) | Canstar (comparison site) | iSelect (comparison site) | Budget Direct (run 1 · on page 1); Bingle (runs 2 & 3 · on page 1) | Bingle (runs 1 & 3 · on page 1); AAMI (run 2 · on page 1) | Budget Direct (run 1 · on page 1); AAMI (runs 2 & 3 · on page 1) | AAMI (run 1 · not on page 1); Bingle (run 2 · on page 1); AAMI (run 3 · on page 1) |
| Car insurance (real sentence) | Finder (comparison site) | RACQ (insurer) | Finder (comparison site) | Budget Direct (all 3 runs · on page 1) | AAMI (all 3 runs · not on page 1) | ROLLiN' (run 1 · not on page 1); Budget Direct (run 2 · on page 1); AAMI (run 3 · not on page 1) | Budget Direct (runs 1 & 2 · on page 1); RACQ (run 3 · on page 1) |
| Hairdresser, Brisbane CBD (short search) | Elysium Hair Brisbane (salon) | Style Magazines (listicle) | Elevate Salon (salon) | Elysium Hair Brisbane (run 1 · on page 1); Halo Hair (runs 2 & 3 · on page 1) | Benscissorhands (Kelvin Grove) (run 1 · not on page 1); Hairland Brisbane City (run 2 · not on page 1); Ido Hair Brisbane (run 3 · on page 1) | Co and Pace Salons (all 3 runs · on page 1) | Elysium Hair Brisbane (all 3 runs · on page 1) |
| Hairdresser, Brisbane CBD (real sentence) | Fresha (booking directory) | Fresha (booking directory) | Bookwell (booking directory) | Rixon Hair (run 1 · not on page 1); Ido Hair Brisbane (run 2 · not on page 1); Halo Hair (run 3 · on page 1) | Elysium Hair Brisbane (all 3 runs · on page 1) | Elysium Hair Brisbane (runs 1 & 3 · on page 1); Elevate Salon (run 2 · on page 1) | Urban Hair Loft (run 1 · on page 1); Hairzoom (run 2 · on page 1); Urban Hair Loft (run 3 · not on page 1) |
| Running shoes (short search) | RunRepeat (review site) | Pedestrian (news site) | Run Stop Shop (retailer) | adidas (all 3 runs · on page 1) | ASICS (runs 1 & 3 · not on page 1); Brooks (run 2 · not on page 1) | Nike (all 3 runs · not on page 1) | ASICS (all 3 runs · not on page 1) |
| Running shoes (real sentence) | ModPod Podiatry (blog) | Runner's World (magazine) | Run Stop Shop (retailer) | ASICS (run 1 · not on page 1); Brooks (runs 2 & 3 · not on page 1) | ASICS (run 1 · not on page 1); Brooks (runs 2 & 3 · not on page 1) | Brooks (runs 1 & 3 · not on page 1); ASICS (run 2 · not on page 1) | New Balance (run 1 · not on page 1); ASICS (runs 2 & 3 · not on page 1) |

### How much the answers change between runs

Same question, same AI, different round. Overlap is the businesses named in both runs divided by the businesses named in either, averaged over every pair of runs.

| AI answer engine | Overlap between runs | Same top pick |
|---|---:|---:|
| Google AI Overview | 61% | 13 of 24 |
| Perplexity | 64% | 13 of 24 |
| Claude | 50% | 10 of 24 |
| ChatGPT | 56% | 14 of 24 |

## What this means for a business

1. **Answer the specific question people ask.** People ask AI full questions with their own situation in them. A page that says plainly who you suit, what it costs and on what terms (month-to-month, Telstra network, low excess, appointments this week) gives the AI something to match.
2. **Be on the pages AI reads.** The AIs used a lot of comparison sites, review sites and directories, and more than half of the sites they used rank on page 1. Being listed on those sites with correct prices and details gives you a better chance of making the shortlist.
3. **Keep doing SEO, but don't stop there.** Page 1 still matters. Google's AI Overview and the answers to short questions follow search fairly closely. It isn't enough on its own for detailed questions.
4. **Check AI answers more than once.** The same question gave a different top pick about half the time, so a single check tells you little. Ask the questions your customers ask, a few times each, in more than one AI.

### What this study didn't cover

- Google's Gemini app and Microsoft Copilot weren't tested.
- 8 questions in 4 categories. Other industries, especially local services, may behave differently.
- We measured which businesses the AIs recommend. We didn't test why they picked them. The next study would test whether a business that adds pages answering specific questions starts getting recommended.
- Everything ran on desktop, in Australia. Mobile and other countries may differ.

## Summary

- 59% of the businesses Perplexity, Claude and ChatGPT recommended weren't on page 1 of Google, Bing or Brave. It held in all three rounds.
- Specific questions get a different, shorter list. 37 to 47% of those businesses don't rank even for the short search.
- Half of the AI top picks weren't on page 1 of any engine.
- AI answers change between runs, so you need to check more than once to know where you stand.

The full write-up is at [hopsysv.com](https://hopsysv.com/field-notes/ai-recommended-businesses-vs-google-australia).

## The questions

Each topic was asked two ways: a short keyword search and a real sentence with needs and a budget. The exact wording is in [`data/questions.csv`](data/questions.csv).

| ID | Category | Style |
|---|---|---|
| PH-short / PH-long | Phone plans | short / sentence |
| CI-short / CI-long | Car insurance (Queensland) | short / sentence |
| HD-short / HD-long | Hairdresser, Brisbane CBD | short / sentence |
| RS-short / RS-long | Running shoes | short / sentence |

## How we tested

1. **8 questions:** 4 topics, each as a short search and as a real sentence.
2. **7 engines:** Google, Bing and Brave, plus Google AI Overview, Perplexity, Claude and ChatGPT.
3. **Record:** every search top 10 and map pack, every AI answer and the sites it used, with screenshots.
4. **Check:** each recommended business against page 1 of all three search engines.
5. **Repeat:** the whole test 3 times, between 5 and 7 December 2026.

Engine settings:

- **Google:** google.com.au. Round 1: signed out, location set to Brisbane QLD, personalisation off. Rounds 2 and 3: signed in, with personalised results turned off in the URL (`pws=0`).
- **Bing:** bing.com, Australian results by location. Bing's first page often held only 2 organic results, so its top 10 continues onto pages 2 and 3. The screenshot shows page 1.
- **Brave Search:** search.brave.com, signed out, region Australia. Brave runs its own index.
- **Google AI Overview:** the AI summary on the same Google results page.
- **Perplexity:** signed-in free account, a new session per question. Perplexity said it assumed Australia from the timezone (AEST). In rounds 2 and 3 sources were read from the answer's Links tab, which sometimes listed fewer sites than the "N sources" count.
- **Claude:** claude.ai, Sonnet 5.5 (Medium), incognito chat, web search on. Round 1 needed a person to approve each web-page fetch; in rounds 2 and 3 the permission mode was Auto. In round 2 Claude answered "hairdresser brisbane cbd" with salon cards and no linked sources, so that answer has businesses but no sources.
- **ChatGPT:** chatgpt.com, signed-in free account, Temporary Chat, personalisation off, web search on.

Definitions:

- **"On page 1"** means the business's own website is in that engine's organic top 10, or the business is in its map pack, for the same question and round. Ads don't count. For running shoes the business is the shoe brand.
- **Recommendations** were read from each answer by hand. A business counts if the answer puts it forward as an option. Not counted: insurers named only as CTP providers, businesses the answer says to avoid, phone networks named only as a network, and shops named only as places to buy.
- **Sources** are the websites each AI linked. Google AI Overview shows source names, which were matched to websites by hand.
- **Data collection:** the browser work, screenshots and first-pass coding were done with Claude (Anthropic) driving a browser, then checked by hand.

### Limits

- Each question was asked 3 times per AI. Answers vary between runs, so treat a single answer as one example.
- 8 questions is a small sample. The pattern held in every round, but exact percentages would move with more questions.
- Dates: round 1 Google, AI Overview, Perplexity and Claude on 5 Dec 2026; Bing, Brave and ChatGPT on 7 Dec 2026. Rounds 2 and 3 both ran on 7 Dec, so they are closer to each other than to round 1.
- Google was signed in for rounds 2 and 3, and one AI Overview mentioned the Gold Coast, so Google may have used a location other than Brisbane. Bing and Brave used the connection's location (Australia).
- In rounds 2 and 3 ChatGPT showed some sources as short labels (e.g. "Finder +2") and the extra sources weren't captured, so its source counts are low.
- The short-search check for specific answers (section 7 of `score.py`) matches websites and map-pack names automatically. On the short questions it agrees with our hand check (the `on_any_p1` column) for 291 of 294 businesses.
- Bing and Brave results were almost identical between rounds 2 and 3. Bing showed no Copilot answer in rounds 2 and 3. Bing and Brave sometimes showed their own AI answer box; these were noted in `observations.csv` but not scored.

## Data files

| File | One row per |
|---|---|
| `data/questions.csv` | question |
| `data/roundN/search_results.csv` | search result: engine, question, type (`organic`, `map_pack`, `ad`), position, domain |
| `data/roundN/recommendations.csv` | business an AI recommended, with `on_google_p1`, `on_bing_p1`, `on_brave_p1`, `on_any_p1` (1 = yes) |
| `data/roundN/sources.csv` | website an AI cited, with whether it is in each engine's top 10 |
| `data/roundN/top_picks.csv` | each AI's main recommendation |
| `data/round1/observations.csv` | written notes on each answer (round 1) |
| `data/roundN/raw/*.json` | the raw notes each engine's data was coded from |
| `data/roundN/raw/coding.json` | rounds 2 and 3: the hand-coded business list and top pick for each AI answer |
| `screenshots/roundN/<question>/<engine>_runN.jpg` | full-page screenshot of every answer and results page |

Google AI Overview appears on Google's results page, so its screenshot is `google_runN.jpg`. Round N is run N: round 2 files end `_run2`.

## Reproduce the numbers

```
python analysis/score.py            # all rounds
python analysis/score.py --round 1
```

No packages needed beyond Python 3. Where each number comes from:

| `score.py` section | README section |
|---|---|
| 1 | Visibility by search engine |
| 2 | How we get 59% |
| 3 and 7 | Specific questions get a different list of businesses |
| 4 | Sources in a search engine's top 10 (52 to 67%) |
| 5 | Top picks not on page 1 (48 of 96) |
| 6 | How much the answers change between runs |

## Licence

Data and screenshots: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may reuse them with credit. Code: MIT.
Screenshots show third-party search and AI products and are included as research evidence.
