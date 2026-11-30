"""Check a Short's opening against strategy.md before recording the voice.
Usage: python3 hook_check.py scriptNNN.json [hook_type]
Why: on 2026-11-30 the retention curves showed the biggest drop at ~5-7 s on almost every Short, exactly where
sentence 2 switched to background (dates, venues, "first up", "meet X"). #19 lost 46% of viewers in 2 s there.
#21, whose sentence 2 raised the stakes ("And get this..."), kept 92% at 11 s and 81% retention overall.
Prints WARN lines; exit code 1 if any. Fix the script, don't ignore the warning.
"""
import json, re, sys

BACKGROUND = [
    r"\b(jan|feb|mar|apr|jun|jul|aug|sep|sept|oct|nov|dec)\b\.?\s*\d",
    r"\b(january|february|march|april|may|june|july|august|september|october|november|december)\s+\d",
    r"\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b",
    r"^(first up|meet |it's the |here's |for the week|so,? |basically|quick context|for context|background)",
    r"\b(opening night|was held|took place|announced on|released on|debuted (it )?(live )?on)\b",
]
STAKES = r"(get this|but |catch|twist|wild|plot twist|wait|and it gets|even|anyway|only|never|record|first|doesn't|isn't|wasn't|now\b|coming back|the reason|here's why|\?|!)"


def main():
    path = sys.argv[1]
    hook = sys.argv[2] if len(sys.argv) > 2 else ""
    sents = [s["text"] for s in json.load(open(path, encoding="utf-8"))]
    warns = []
    if hook == "nobody_talking_about":
        warns.append("hook_type nobody_talking_about is dropped (4 Shorts: median 114 views vs 343-568 for the others)")
    w1 = len(sents[0].split())
    if w1 > 16:
        warns.append(f"sentence 1 has {w1} words; keep it to ~12-15")
    # sentence 2 (and 3 if 1+2 are short) play inside the 3-12 s danger zone
    zone = sents[1:3] if len((sents[0] + " " + sents[1]).split()) <= 28 else sents[1:2]
    for i, s in enumerate(zone, start=2):
        low = s.lower().strip()
        for pat in BACKGROUND:
            if re.search(pat, low):
                warns.append(f"sentence {i} reads like background ({pat!r}): {s!r}. Move it after ~12 s; "
                             "put a second number, a twist or the payoff tease here instead")
                break
    if not re.search(STAKES, sents[1].lower()):
        warns.append(f"sentence 2 has no stakes-raiser (twist, catch, second number, question): {sents[1]!r}")
    for w in warns:
        print("WARN:", w)
    if not warns:
        print("OK: opening follows the 5-11 s rule")
    sys.exit(1 if warns else 0)


if __name__ == "__main__":
    main()
