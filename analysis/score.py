"""Reproduces every headline number from the CSVs in data/.

Usage:  python analysis/score.py            (all rounds found)
        python analysis/score.py --round 1

A recommended business counts as "on page 1" of an engine if its own website is in
that engine's organic top 10, or it appears in that engine's map pack, for the same
question. Ads never count. The on_*_p1 columns in recommendations.csv hold that check.
"""
import csv, os, re, sys
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
AIS = ["Google AI Overview", "Perplexity", "Claude", "ChatGPT"]
STANDALONE = ["Perplexity", "Claude", "ChatGPT"]

def load(name, rnd):
    rows = []
    for d in sorted(os.listdir(ROOT)):
        if d.startswith("round") and (rnd is None or d == f"round{rnd}"):
            p = os.path.join(ROOT, d, name)
            if os.path.exists(p):
                rows += list(csv.DictReader(open(p, encoding="utf-8")))
    return rows

def pct(h, t): return f"{100*h/t:5.1f}%" if t else "   - "

def main():
    rnd = int(sys.argv[sys.argv.index("--round")+1]) if "--round" in sys.argv else None
    rec, src = load("recommendations.csv", rnd), load("sources.csv", rnd)
    style = {r["question_id"]: r["style"] for r in csv.DictReader(open(os.path.join(ROOT, "questions.csv"), encoding="utf-8"))}

    print("\n1. Recommended businesses on page 1, by search engine")
    print(f"{'AI':20} {'n':>4} {'Google':>7} {'Bing':>7} {'Brave':>7} {'Any':>7}")
    any_rate = {}
    for ai in AIS:
        r = [x for x in rec if x["ai"] == ai]; n = len(r)
        c = {k: sum(int(x[k]) for x in r) for k in ("on_google_p1","on_bing_p1","on_brave_p1","on_any_p1")}
        any_rate[ai] = c["on_any_p1"] / n if n else 0
        print(f"{ai:20} {n:4} {pct(c['on_google_p1'],n):>7} {pct(c['on_bing_p1'],n):>7} {pct(c['on_brave_p1'],n):>7} {pct(c['on_any_p1'],n):>7}")

    print("\n2. Headline: share NOT on page 1 of any engine (Perplexity, Claude, ChatGPT)")
    r = [x for x in rec if x["ai"] in STANDALONE]
    h = sum(int(x["on_any_p1"]) for x in r)
    print(f"   Pooled (every business counts once):  {pct(len(r)-h, len(r))}  ({len(r)-h} of {len(r)})")
    eq = sum(1 - any_rate[a] for a in STANDALONE) / len(STANDALONE)
    print(f"   Equal weight per AI (headline):        {100*eq:5.1f}%")
    qrate = defaultdict(list)
    for ai in STANDALONE:
        by_q = defaultdict(list)
        for x in rec:
            if x["ai"] == ai: by_q[(x["question_id"], x.get("run","1"))].append(int(x["on_any_p1"]))
        qrate[ai] = sum(1 - sum(v)/len(v) for v in by_q.values()) / len(by_q)
    print(f"   Equal weight per AI and per question:  {100*sum(qrate.values())/len(qrate):5.1f}%")

    print("\n3. Short search vs real sentence (share on page 1 of any engine)")
    print(f"{'AI':20} {'biz short':>10} {'biz long':>10} {'src short':>10} {'src long':>10}")
    for ai in AIS:
        out = []
        for rows, key in ((rec, "on_any_p1"), (src, "in_any_top10")):
            for st in ("Short search", "Real sentence"):
                s = [int(x[key]) for x in rows if x["ai"] == ai and style[x["question_id"]] == st]
                out.append(pct(sum(s), len(s)))
        print(f"{ai:20} " + " ".join(f"{o:>10}" for o in out))

    print("\n4. Sources the AI used that are in a search engine's top 10")
    for ai in AIS:
        s = [x for x in src if x["ai"] == ai]
        print(f"{ai:20} Google {pct(sum(int(x['in_google_top10']) for x in s), len(s))}   any {pct(sum(int(x['in_any_top10']) for x in s), len(s))}   (n={len(s)})")

    tp = [x for x in rec if x["is_top_pick"] == "1"]
    print(f"\n5. Top picks not on page 1 of any engine: {sum(1 for x in tp if x['on_any_p1']=='0')} of {len(tp)}")

    runs = sorted({x["round"] for x in rec})
    if len(runs) > 1:
        print("\n6. Consistency between runs of the same question")
        print("   overlap = businesses named in both runs / businesses named in either (averaged over questions and run pairs)")
        print(f"{'AI':20} {'overlap':>8} {'same top pick':>14}")
        pairs = [(a, b) for i, a in enumerate(runs) for b in runs[i+1:]]
        for ai in AIS:
            names = defaultdict(set); top = {}
            for x in rec:
                if x["ai"] == ai:
                    names[(x["question_id"], x["round"])].add(x["business"])
                    if x["is_top_pick"] == "1": top[(x["question_id"], x["round"])] = x["business"]
            qs = sorted({q for q, _ in names})
            ov = [len(names[(q,a)] & names[(q,b)]) / len(names[(q,a)] | names[(q,b)]) for q in qs for a, b in pairs]
            same = sum(top.get((q,a)) == top.get((q,b)) for q in qs for a, b in pairs)
            print(f"{ai:20} {pct(sum(ov), len(ov)):>8} {same:>6} of {len(qs)*len(pairs)}")

    print("\n7. Short search vs real sentence: a fairer comparison")
    print("   Long sentences typed into a search engine return mostly articles and forums, so their page 1")
    print("   holds few businesses. Here each business from a real-sentence answer is also checked against")
    print("   page 1 of the SHORT search for the same topic and round.")
    sr = load("search_results.csv", rnd)
    norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
    def on_p1(biz, key, q, rd):
        rows = [x for x in sr if x["question_id"] == q and x["round"] == rd]
        org = {x["domain"] for x in rows if x["result_type"] == "organic" and int(x["position"]) <= 10}
        k = key.lower()
        if k and any(k in d for d in org): return 1
        nb = norm(biz); maps = [norm(x["name"]) for x in rows if x["result_type"] == "map_pack"]
        return int(bool(nb) and any(m and (nb in m or m in nb) for m in maps))
    print(f"{'AI':20} {'long search p1':>15} {'short search p1':>16} {'short/long overlap':>19}")
    for ai in AIS:
        L = [x for x in rec if x["ai"] == ai and style[x["question_id"]] == "Real sentence"]
        own = sum(int(x["on_any_p1"]) for x in L)
        sh = sum(on_p1(x["business"], x["website_key"], x["question_id"].replace("-long", "-short"), x["round"]) for x in L)
        ov = []
        for q in {x["question_id"] for x in L}:
            for rd in {x["round"] for x in rec}:
                a = {x["business"] for x in rec if x["ai"] == ai and x["question_id"] == q.replace("-long", "-short") and x["round"] == rd}
                b = {x["business"] for x in rec if x["ai"] == ai and x["question_id"] == q and x["round"] == rd}
                if a | b: ov.append(len(a & b) / len(a | b))
        print(f"{ai:20} {pct(own, len(L)):>15} {pct(sh, len(L)):>16} {pct(sum(ov), len(ov)):>19}")
    print("   overlap = businesses in both the short and the long answer / businesses in either (same AI, same round)")
    print("\n   Share of organic top-10 results that are a business the AIs recommended for that topic")
    for st in ("Short search", "Real sentence"):
        hit = tot = 0
        for q in [k for k, v in style.items() if v == st]:
            keys = {x["website_key"].lower() for x in rec if x["question_id"][:2] == q[:2] and x["website_key"]}
            org = [x["domain"] for x in sr if x["question_id"] == q and x["result_type"] == "organic" and int(x["position"]) <= 10]
            tot += len(org); hit += sum(any(k in d for k in keys) for d in org)
        print(f"   {st:15} {pct(hit, tot)}")

if __name__ == "__main__":
    main()
