![cover](cover.svg)

# The McDonald's Balloon Experiment: Give First, Sell More

> **TL;DR:** Some McDonald's restaurants in Brazil and Colombia handed kids a balloon either on the way in or on the way out. When the balloon came first, the family check was reportedly 25% higher, coffee included. It's a small, unpublished consultant test, so treat the exact number loosely. But the idea behind it (a gift before the decision pulls harder than the same gift after) holds up in peer-reviewed studies.

**Spark:** "McDonald's gave kids balloons before vs. after their visit, and the 'before' group spent more" · **Angle:** case study · **Date:** 2026-11-18

## The claim vs. reality

The version going around: McDonald's gave balloons to kids either when they walked in or when they left, and the families who got them on the way in spent more.

That's mostly right, and here's where it comes from. Robert Cialdini tells the story in *Influence, New and Expanded* (2021) and on podcasts [1][2]. In his telling:

- It ran in a set of McDonald's restaurants in **Brazil and Colombia**.
- In half the locations kids got a balloon **as they entered**. In the other half, **as they left**.
- The total family check was **25% higher** when the balloon came first.
- Coffee orders went up **20%**, and kids don't order coffee.

What the viral posts leave out is who ran it. The book credits it to Steve Martin and Helen Mankin of Influence at Work, Cialdini's own consulting firm, and calls it "a small study" [1]. The one academic paper I found that cites it points to a 2020 Influence at Work web page, not a journal [3]. I couldn't find a paper, a sample size, a store count, or a significance test anywhere.

So the honest verdict:

| Claim | Status |
|---|---|
| The test happened | Reported by its own authors' firm, not independently checked |
| +25% family check | One reported number, no sample size or error bars published |
| +20% coffee | Same source, same caveats |
| "Give first beats give after" as a principle | Well supported by peer-reviewed field studies (below) |

## How it works

The mechanism is the norm of reciprocity: when someone does you a favor, you feel a pull to pay it back [4]. The trick in the balloon test is timing. A gift only creates a debt you can repay if there's still a decision left to make.

```mermaid
flowchart LR
    A["Balloon at the door"] --> B["Parent feels a small debt"]
    B --> C["Ordering decision"]
    C --> D["Bigger check, more coffee"]
    E["Balloon at the exit"] --> F["Debt, but nothing left to buy"]
    F --> G["Goodwill fades before next visit"]
```

Same balloon, same cost. The entry balloon lands while the family is still choosing. The exit balloon lands after the money's spent.

A gift to a kid works on the parent too. Cialdini's own line on this is "a gift to my child is a gift to me" [1]. The coffee number fits: kids don't drink it, so it's the adults paying back.

## Deep dive

### The balloon study is thin, but it isn't alone

Since the McDonald's data isn't public, the better question is whether the same pattern shows up in studies you can actually read. It does.

**Gift on entry at a fast-food restaurant (Friedman & Rahman, 2011)** [5]. This is the closest match I found. In a small urban fast-food spot, 300 customers were split into four groups of 75:

| Condition | Avg spend |
|---|---|
| No greeting, no gift | $7.11 |
| Greeting only | $8.39 |
| Greeting + key chain | $9.39 |
| Greeting + cup of yogurt | $10.41 |

The differences were significant (ANOVA F = 5.70, p = .0008). Compare the yogurt group to greeting-only and you get about **+24%**, which is almost the same as the balloon number. The key chain, a gift you can't eat, still got about **+12%**. One restaurant, one paper, a lower-tier journal. Still, it's a real dataset with the gift timed at the door.

**Candy with the check (Strohmetz et al., 2002)** [6]. Here the "purchase" is the tip. In one experiment, one piece of candy with the bill moved tips from 18.95% to 19.59%. Two pieces got 21.62%. The best version was one piece, then the server coming back with a second "just for you": 22.99%, about 21% over no candy. How the gift feels matters as much as what it is.

**A Coke before the ask (Regan, 1971)** [7]. The lab classic. A stranger who bought participants a soft drink unprompted later sold them more raffle tickets than one who didn't, even when people didn't especially like him. The debt worked on its own.

### Timing is where the balloon story gets interesting

Burger and colleagues (1997) [8] tested what happens when the payback chance comes later. A stranger gave people a free soft drink, then asked a favor either 5 minutes or 1 week later:

| Condition | Agreed |
|---|---|
| Favor, asked 5 minutes later | 93.8% (30 of 32) |
| Favor, asked 1 week later | 75.8% (25 of 33) |
| No favor | 65.6% (21 of 32) |

The 1-week group wasn't significantly different from no favor at all. So a gift at the exit isn't just "a bit worse." By the next visit most of the pull is gone. That's the real lesson of the balloon test: a gift at the exit buys goodwill, but by the time it could pay off, most of the pull has worn off.

### Where it breaks

- **Gifts that feel like bait.** Reciprocity works when the gift reads as a favor. If it reads as a tactic, it can flip into resistance. I didn't find hard numbers for this in a restaurant setting, so it's a caution, not a stat.
- **Small store-level tests.** "Half the locations" can mean very few stores per group. The simulation below shows how easy it is to see a 25% gap by luck when you only compare a couple of stores.
- **Novelty.** None of these studies ran for months. A balloon every visit might stop feeling like a gift.

## Apply it

`code/balloon_timing.py` is a small model in plain Python (no installs). It does three things:

1. **Unit economics.** What a "give first" lift is worth per store per day, against the cost of the balloons.
2. **Timing curve.** Fits a decay to the Burger et al. numbers and asks how much of the pull is left when the next purchase happens.
3. **Noise check.** Simulates a store-level test like the McDonald's one and counts how often a 25%+ gap shows up by chance.

Run it:

```bash
python3 code/balloon_timing.py
```

Real output:

```
1) Same balloon, two timings. Daily numbers for one store
   balloon spend/day: $27.00 (identical for 'before' and 'after')
   Cialdini/Martin & Mankin (reported, +25%)
      extra revenue/day $360.00  profit after balloons $81.00  (break-even lift 6.25%)
   Friedman & Rahman 2011 (yogurt gift vs greeting only, +24%)
      extra revenue/day $346.70  profit after balloons $77.01  (break-even lift 6.25%)
   Friedman & Rahman 2011 (key chain vs greeting only, +12%)
      extra revenue/day $171.63  profit after balloons $24.49  (break-even lift 6.25%)
   Skeptic (+5%)
      extra revenue/day $72.00  profit after balloons $-5.40  (break-even lift 6.25%)

2) How much 'I owe you' is left when the next buying decision comes
   fitted half-life of the extra pull: 4.8 days (from Burger et al. 1997)
   balloon at the door, order 2 min later     100.0% of the full effect
   balloon at exit, next visit in 3 days       64.7% of the full effect
   balloon at exit, next visit in 14 days      13.1% of the full effect
   balloon at exit, no purchase left today      0.0% of the full effect

3) How often does a store-level test show a gap of 25%+ ?
   stores/arm | true lift 0% | true lift 5% | true lift 25%
            1 |        15.9% |        21.2% |         50.4%
            2 |         7.9% |        13.2% |         50.1%
            4 |         2.7% |         5.7% |         49.0%
           10 |         0.0% |         0.6% |         49.5%
           30 |         0.0% |         0.0% |         49.6%
```

How to read it:

- With these dials, the balloon pays for itself above a **6.25%** lift. Even the key chain result clears that. The +5% skeptic case loses a little money.
- The exit balloon does nothing for today's check. If the family comes back in 3 days, about two-thirds of the pull is left. After two weeks it's mostly gone.
- With only 1 store per group and **zero** real effect, you'd still see a 25%+ gap about 16% of the time. With 10 stores per group that drops to basically never. Since we don't know how many stores McDonald's used, the 25% could be anywhere from spot-on to inflated.

To try it on your own business, change the constants at the top of the file (`BASE_CHECK`, `BALLOON_COST`, `FAMILIES_PER_DAY`, `FOOD_MARGIN`).

## Assumptions

| Parameter | Value | Anchored to |
|---|---|---|
| Avg family check | $12.00 | Illustrative guess |
| Balloon cost | $0.15 | Illustrative guess |
| Balloons per family | 1.5 | Illustrative guess |
| Family visits per store/day | 120 | Illustrative guess |
| Margin on extra food | 30% | Illustrative guess |
| Lift: +25% | 0.25 | Martin & Mankin via Cialdini [1] (unpublished) |
| Lift: +24% / +12% | 10.41/8.39, 9.39/8.39 | Friedman & Rahman 2011 [5] |
| Lift: +5% | 0.05 | Illustrative skeptic case |
| Compliance now / 1 week / none | 93.8% / 75.8% / 65.6% | Burger et al. 1997 [8] |
| Exponential decay | n/a | Modeling choice; two data points can't confirm the shape |
| Store-to-store spread | 15% | Illustrative guess |
| Family-to-family spread | 60% | Illustrative guess |
| Families per store in test | 300 | Illustrative guess |

## Takeaways

- Give the gift **before** the decision you care about, not after. Same cost, different result.
- The gift doesn't have to be for the buyer. A gift to the kid works on the parent.
- Small and unexpected beats big and expected. The "come back with a second candy" move outperformed two candies at once.
- The 25% figure is a story, not a benchmark. Plan around the peer-reviewed range (roughly 12–24% in one fast-food study) and test it yourself.
- If you run your own test, split by many stores or many days, not two locations.

## Open questions

- How many stores and families were in the McDonald's test, and was the 25% significant?
- Does the effect hold when the balloon is routine, every visit, for months?
- Do exit gifts pay off later through return visits? None of these studies tracked that.
- How much of the lift is reciprocity and how much is a happy kid making the parent stay longer?

## Sources

1. [Cialdini, R. *Influence, New and Expanded* (Harper Business, 2021)](https://www.harpercollins.com/products/influence-new-and-expanded-robert-b-cialdini): chapter 2 tells the balloon study and credits Martin and Mankin.
2. [The Investor's Podcast: Cialdini interview](https://www.theinvestorspodcast.com/millennial-investing/buffett-munger-influence-book/): Cialdini describes the test, the 25% check and the coffee detail.
3. [Claremont McKenna senior thesis on alcohol and tobacco marketing](https://scholarship.claremont.edu/cgi/viewcontent.cgi?article=4226&context=cmc_theses): cites the study as Martin & Mankin (2020), an Influence at Work web page.
4. [Gouldner, A. W. (1960). The norm of reciprocity. *American Sociological Review*](https://doi.org/10.2307/2092623): the classic statement of the norm.
5. [Friedman, H. H., & Rahman, A. (2011). Gifts-upon-entry and appreciatory comments. *International Journal of Marketing Studies*](https://doi.org/10.5539/ijms.v3n3p161): fast-food field experiment, 300 customers.
6. [Strohmetz, D. B., Rind, B., Fisher, R., & Lynn, M. (2002). Sweetening the till. *Journal of Applied Social Psychology*](https://doi.org/10.1111/j.1559-1816.2002.tb00216.x): candy with the check and tipping.
7. [Regan, D. T. (1971). Effects of a favor and liking on compliance. *Journal of Experimental Social Psychology*](https://doi.org/10.1016/0022-1031%2871%2990025-4): the soft drink and raffle ticket study.
8. [Burger, J. M., Horita, M., Kinoshita, L., Roberts, K., & Vera, C. (1997). Effects of time on the norm of reciprocity. *Basic and Applied Social Psychology*](https://doi.org/10.1207/s15324834basp1901_7): reciprocity fades within a week.
