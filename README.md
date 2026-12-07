![cover](cover.svg)

# The McDonald's balloon experiment

The story that keeps going around is that McDonald's gave kids a balloon either when they walked in or when they left, and the families who got it on the way in spent more. Robert Cialdini puts the difference at 25% of the family check, with coffee orders up 20%. The test seems to have happened, but nobody has published the data behind those two numbers, so I wouldn't quote them as a benchmark. The idea underneath it holds up better than the numbers do. A gift given before a purchase decision pulls harder than the same gift given after, and there are peer-reviewed field studies showing that.

## Where the 25% comes from

Cialdini tells the story in *Influence, New and Expanded* (2021) and in interviews [1][2]. In his version the test ran in a set of McDonald's restaurants in Brazil and Colombia. In half the locations kids got a balloon as they came in, and in the other half as they left. When the balloon came first, the total check was 25% higher and coffee orders rose 20% (which matters, since kids don't order coffee).

The detail most retellings drop is who ran it. The book credits Steve Martin and Helen Mankin of Influence at Work, which is Cialdini's own consulting firm, and calls it "a small study" [1]. I found only one academic paper that cites it, and that paper points to a 2020 Influence at Work web page, not a journal article [3]. I looked for a paper, a sample size, a store count or a significance test and couldn't find any of them.

| Claim | Status |
|---|---|
| The test happened | Reported by its own authors' firm, not independently checked |
| +25% family check | One reported number, no sample size or error bars published |
| +20% coffee | Same source, same caveats |
| "Give first beats give after" as a principle | Well supported by peer-reviewed field studies (below) |

## Why a balloon would change what parents order

The mechanism is reciprocity. When someone does you a favor you feel some pressure to pay it back [4], and that pressure only turns into spending if there's still something left to decide. A balloon at the door arrives while the family is choosing what to order. The same balloon at the exit arrives after the money is spent.

```mermaid
flowchart LR
    A["Balloon at the door"] --> B["Parent feels a small debt"]
    B --> C["Ordering decision"]
    C --> D["Bigger check, more coffee"]
    E["Balloon at the exit"] --> F["Debt, but nothing left to buy"]
    F --> G["Goodwill fades before next visit"]
```

A balloon goes to the child, but the parent is the one paying, and Cialdini's line for this is "a gift to my child is a gift to me" [1]. The coffee figure fits that reading, because the extra coffee can only be the adults' doing.

## Studies you can actually check

Since the McDonald's data isn't public, I went looking for the same pattern in studies with real numbers.

The closest match is Friedman and Rahman (2011) [5], a field experiment in a small urban fast-food restaurant. They split 300 customers into four groups of 75:

| Condition | Avg spend |
|---|---|
| No greeting, no gift | $7.11 |
| Greeting only | $8.39 |
| Greeting + key chain | $9.39 |
| Greeting + cup of yogurt | $10.41 |

The differences were significant (ANOVA F = 5.70, p = .0008). Yogurt against greeting-only works out to about +24%, which is very close to the balloon figure, and the key chain (a gift you can't eat) still got about +12%. It's one restaurant and one paper in a lower-tier journal. But it's a real dataset, and the gift is timed at the door, which is exactly the comparison that matters here.

Strohmetz and colleagues (2002) [6] looked at tips instead of orders. One piece of candy with the bill moved tips from 18.95% to 19.59%, and two pieces got 21.62%. The best result came from giving one piece, walking away, and then coming back with a second "just for you": 22.99%, about 21% above no candy. So the way a gift is given changes how much it pulls, not just its size.

Regan (1971) [7] is the lab version. A stranger who bought participants a soft drink without being asked later sold them more raffle tickets than a stranger who didn't, and this held even when people didn't particularly like him.

## The timing result

This is the part of the balloon story I find most interesting, because it explains why the exit balloon does so badly. Burger and colleagues (1997) [8] had a stranger give people a free soft drink and then ask them for a favor either 5 minutes or 1 week later:

| Condition | Agreed |
|---|---|
| Favor, asked 5 minutes later | 93.8% (30 of 32) |
| Favor, asked 1 week later | 75.8% (25 of 33) |
| No favor | 65.6% (21 of 32) |

After a week, the favor group wasn't significantly different from people who got nothing. Applied to the restaurant, the exit balloon probably does create some goodwill, but most of it is gone by the time the family could act on it.

There are a few reasons to be careful with all this. If a gift starts to feel like a sales tactic, the effect can reverse into resistance; I didn't find numbers on that in a restaurant setting, so I'm treating it as a caution and not a result. None of these studies ran for months either, and a balloon on every visit might stop feeling like a gift at all. And a store-level test with "half the locations" might mean very few stores per group, which is what the code below looks at.

## How much a 25% gap from a few stores tells you

`code/balloon_timing.py` is plain Python with no installs. It does three things. It prices out what a give-first lift is worth for one store against the cost of the balloons; it fits a decay curve to the Burger et al. numbers to estimate how much of the pull is left by the next purchase; and it simulates a store-level test like the McDonald's one to count how often a 25%+ gap shows up by chance.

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

With these dials the balloon pays for itself above a 6.25% lift, so even the key chain result clears it and only the +5% skeptic case loses money. The exit balloon adds nothing to today's check. If the family comes back three days later about two thirds of the pull is still there, and after two weeks very little is.

The third table is the one I'd show anyone quoting the 25%. With one store per group and no real effect at all, a gap of 25% or more still shows up about 16% of the time. With ten stores per group it basically never does. We don't know how many stores McDonald's used, so the reported number could be close to right or well inflated. To try the model on a different business, change `BASE_CHECK`, `BALLOON_COST`, `FAMILIES_PER_DAY` and `FOOD_MARGIN` at the top of the file.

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

## What I'd still want to know

The obvious gap is the McDonald's test itself: how many stores and families were in it, and whether the 25% was statistically significant. Beyond that, none of the studies above followed customers over time, so I can't say whether exit gifts pay off later through return visits, or whether a balloon handed out on every visit for months keeps working. I'd also like to separate reciprocity from a simpler explanation, that a happy kid with a balloon lets the parent stay longer and order more.

If I were running this in a real business, I'd plan around the peer-reviewed range (about +12% to +24% in the one fast-food study) and split the test across many stores or many days, not two locations.

## Sources

1. [Cialdini, R. *Influence, New and Expanded* (Harper Business, 2021)](https://www.harpercollins.com/products/influence-new-and-expanded-robert-b-cialdini): chapter 2 tells the balloon study and credits Martin and Mankin.
2. [The Investor's Podcast: Cialdini interview](https://www.theinvestorspodcast.com/millennial-investing/buffett-munger-influence-book/): Cialdini describes the test, the 25% check and the coffee detail.
3. [Claremont McKenna senior thesis on alcohol and tobacco marketing](https://scholarship.claremont.edu/cgi/viewcontent.cgi?article=4226&context=cmc_theses): cites the study as Martin & Mankin (2020), an Influence at Work web page.
4. [Gouldner, A. W. (1960). The norm of reciprocity. *American Sociological Review*](https://doi.org/10.2307/2092623): the classic statement of the norm.
5. [Friedman, H. H., & Rahman, A. (2011). Gifts-upon-entry and appreciatory comments. *International Journal of Marketing Studies*](https://doi.org/10.5539/ijms.v3n3p161): fast-food field experiment, 300 customers.
6. [Strohmetz, D. B., Rind, B., Fisher, R., & Lynn, M. (2002). Sweetening the till. *Journal of Applied Social Psychology*](https://doi.org/10.1111/j.1559-1816.2002.tb00216.x): candy with the check and tipping.
7. [Regan, D. T. (1971). Effects of a favor and liking on compliance. *Journal of Experimental Social Psychology*](https://doi.org/10.1016/0022-1031%2871%2990025-4): the soft drink and raffle ticket study.
8. [Burger, J. M., Horita, M., Kinoshita, L., Roberts, K., & Vera, C. (1997). Effects of time on the norm of reciprocity. *Basic and Applied Social Psychology*](https://doi.org/10.1207/s15324834basp1901_7): reciprocity fades within a week.

Started from a reel claiming McDonald's gave kids balloons before vs. after their visit and the "before" group spent more, November 18, 2026.
