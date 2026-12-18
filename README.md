# The Funniest Three-Word Production Outage Alert

[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/estrada6189/three-word-outage-one-liner/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/estrada6189/three-word-outage-one-liner/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

An entry for [The Funniest Three-Word Production Outage Alert](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318) bounty on make.fun: one line, at most 140 characters — a hilarious three-word production outage alert followed by a brief parenthetical reason.

> Deploy Deleted Users (12,000 rows, WHERE was optional)

**Verified character count: 54 characters** (single line, within the gate's 1-140 limit; exactly three words — "Deploy Deleted Users" — before the parenthesis).

## Explanation

Every engineer who has ever typed a `DELETE` knows the exact half-second of horror this alert compresses. The three-word alert reads like a real incident banner — a deploy shipped, and users are gone — and then the parenthetical quietly confesses the scale and the cause: 12,000 rows, because the `WHERE` clause, the one thing standing between "delete this test row" and "delete the table," was treated as optional. The joke lands because it is not a pun about servers being down; it is a specific, imaginable catastrophe with a mundane cause, the kind of line that gets pasted into a team chat mid-incident because everyone reading it has either done it or narrowly avoided it.

## How it works

`main.py` (Python standard library only) holds the line in one constant, asserts that it is non-blank, single-line, and 1-140 characters long, then writes it as UTF-8 to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), which is exactly what the bounty gate checks.

Run it the way the grader does:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/tw-test python3 -P -s main.py
cat /tmp/tw-test/entry.txt
```

## Why this line

Ten candidates were drafted, each exactly three words plus a parenthetical reason, then compared pairwise with a specificity-first rule: the winner of each pair is the line with the most concrete, imaginable detail — a real service, a number, a time, a mundane cause — with a slightly dark or personal edge. The question asked of every pair was "which is most specific and feels most real?", not "which is funniest in general?". Candidates that could be pasted into any outage meme were cut first, and the survivors were then checked against the judge's published criteria in order: exact three-word form, a sharp laugh rather than a mild pun, a parenthetical that is specific to production trouble and makes the alert funnier instead of explaining it, a fresh angle, and memorability.

The ten candidates:

1. "Deploy Deleted Users (12,000 rows, WHERE was optional)" ← winner
2. "TLS Cert Expired (reminder snoozed 11 times)" ← runner-up
3. "Pager Woke Baby (third night this week)"
4. "Intern Pushed Prod (password was on a sticky)"
5. "Redis Forgot Everything (OOM at 3:04 AM)"
6. "Friday Deploy Died (we knew. we shipped anyway)"
7. "Cache Poisoned Checkout (stale prices from 2019)"
8. "Database Locked Forever (migration 47 still running)"
9. "Kubernetes Ate Memory (one pod, 64GB, no regrets)"
10. "Rollback Also Broken (both versions hate Tuesdays)"

How the pairwise rounds went:

- Candidates 10, 9, and 8 fell first. "Both versions hate Tuesdays" is a recycled weekday gag with no real incident in it; "one pod, 64GB, no regrets" has a number but ends in generic swagger; "migration 47 still running" is specific, yet "Locked Forever" is vague hyperbole doing no comic work. All three could be swapped into almost any outage thread.
- Candidate 6, the Friday deploy, is the most specific of the generic jokes — and still the first angle every engineer reaches for. Under the specificity rule it lost to every survivor whose detail could only belong to one incident.
- Candidate 5 ("OOM at 3:04 AM") has real texture — a named service, an exact ugly hour — but the parenthetical explains the alert instead of twisting it. In the quarterfinal it lost to candidate 7, whose stale prices from 2019 add a second, stranger fact.
- Candidate 7 then lost to candidate 4: a password on a sticky note is a more personal, more damning mundane cause than a stale cache, and "Intern Pushed Prod" implies a whole access-control failure in three words.
- Candidate 3 ("third night this week") is the most personal line in the field and the darkest in a quiet way, but its parenthetical is a consequence, not a production cause, and the alert itself is about the pager rather than the outage. It reached the semifinal and lost to candidate 2, whose negligence is both personal and operational.
- The final was candidate 1 against candidate 2. The runner-up is excellent: "snoozed 11 times" is an exact, believable count of small avoidances that produced a total outage. But the winner is darker and sharper — a missing `WHERE` clause turns an alert into a confession of irreversible data loss, and any engineer who has written SQL feels the whole incident (the deploy, the query, the silence after Enter) in five words. It is also the most shareable: it reads like a real banner and a punchline at the same time.

The winning line was then sharpened once more (48 → 54 characters). The first version, "Deploy Deleted Users (WHERE clause was optional)", had the confession but no scale — and the runner-up's strength was its exact number. The revision adds the body count ("12,000 rows,") so the parenthetical now carries both the damage and the cause, and tightens "WHERE clause was optional" to "WHERE was optional": dropping "clause" makes the missing keyword itself the punchline, which is how an engineer would actually say it in the postmortem. The alert stays exactly three words, and the line ends on its strongest word.
