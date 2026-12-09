![cover](cover.svg)

# The McDonald's balloon experiment

The story that keeps going around is that McDonald's gave kids a balloon either when they walked in or when they left, and the families who got it on the way in spent more. Robert Cialdini puts the difference at 25% of the family check, with coffee orders up 20%. The test probably did happen; the consulting firm that ran it says its series of tests covered 16 restaurants. But it has never published the family counts or a significance test behind those two numbers, so I wouldn't quote them as a benchmark. The idea underneath holds up better than the numbers do, though the evidence for it is indirect. A field experiment in a fast-food restaurant found that a gift at the door raised what people spent, and a lab study found the pull of a favor fades within a week. Put together, a balloon handed out after the family has paid should do much less. I didn't find any study that tests before against after directly.

## Where the 25% comes from

Cialdini tells the story in *Influence, New and Expanded* (2021) and in interviews [1][2]. In his version the test ran in a set of McDonald's restaurants in Brazil and Colombia. In half the locations kids got a balloon as they came in, and in the other half as they left. When the balloon came first, the total check was 25% higher and coffee orders rose 20%.

Most retellings leave out who ran it. The book credits Steve Martin and Helen Mankin of Influence at Work, which is Cialdini's own consulting firm, and calls it "a small study" [1]. I found one academic paper that cites it, and that paper points to a 2020 Influence at Work web page, not a journal article [3]. The firm's own slide deck from 2020 [9] adds the only design detail I could find: "a series of experiments in 16 restaurants (8 treatment and 8 control)" that also tested "most popular" labels on the menu. It shows the balloon result as +25 and +20 "pp" against control, and that's all. It gives no family counts or error bars, and it doesn't say whether all 16 restaurants were part of the balloon test.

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

A balloon goes to the child, but the parent is the one paying, and Cialdini's line for this is "a gift to my child is a gift to me" [1]. The coffee figure fits that reading, because kids don't order coffee.

## Studies you can actually check

Since the McDonald's data isn't public, I went looking for the same pattern in studies with real numbers.

The closest match is Friedman and Rahman (2011) [5], a field experiment in a small urban fast-food restaurant. They split 300 customers into four groups of 75:

| Condition | Avg spend |
|---|---|
| No greeting, no gift | $7.11 |
| Greeting only | $8.39 |
| Greeting + key chain | $9.39 |
| Greeting + cup of yogurt | $10.41 |

The overall differences were significant (ANOVA F = 5.70, p = .0008). Yogurt against greeting-only works out to about +24%, which is very close to the balloon figure. The key chain got about +12% over greeting-only, but in the authors' follow-up tests that gap wasn't significant, and they concluded the yogurt and the key chain had about the same effect. It's one restaurant and one paper in a lower-tier journal. And it only covers half of the balloon comparison: the gift comes at the door, before anyone orders, and there's no group that got a gift after paying.

Strohmetz and colleagues (2002) [6] looked at tips instead of orders, with about 20 tables per condition. One piece of candy with the bill moved tips from 18.95% to 19.59%, which is too small to mean much at that sample size, and two pieces got 21.62%. The best result came when the server gave one piece, walked away and then came back with a second "just for you": 22.99%, about 21% above no candy.

Regan (1971) [7] is the lab version. A stranger who bought participants a soft drink without being asked later sold them more raffle tickets than a stranger who didn't, and this held even when people didn't particularly like him.

## The timing result

This is the closest thing to evidence about the exit balloon. Burger and colleagues (1997) [8] had a stranger give people a free soft drink and then ask them for a favor either 5 minutes or 1 week later:

| Condition | Agreed |
|---|---|
| Favor, asked 5 minutes later | 93.8% (30 of 32) |
| Favor, asked 1 week later | 75.8% (25 of 33) |
| No favor | 65.6% (21 of 32) |

The drop from 5 minutes to a week was significant (χ² = 4.04, p < .05), and after a week the favor group wasn't significantly different from people who got nothing. Applied to the restaurant, the exit balloon probably does create some goodwill, but unless the family comes back within a few days, most of it is gone by the time they could act on it. With about 32 people per group these are rough numbers, and the request was a favor, not a purchase.

Two more cautions. If a gift starts to feel like a sales tactic, the effect can reverse into resistance; I didn't find numbers on that in a restaurant setting, so I'm treating it as a caution and not a result. None of these studies ran for months either, and a balloon on every visit might stop feeling like a gift at all.

## What the code checks

`code/balloon_timing.py` is plain Python with no installs. It prices out what a give-first lift is worth for one store against the cost of the balloons. It fits a decay curve to the Burger et al. numbers to estimate how much of the pull is left by the next purchase. And it simulates a store-level test like the McDonald's one to count how often a 25%+ gap shows up by chance.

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
            8 |         0.1% |         1.1% |         49.1%
           10 |         0.0% |         0.6% |         50.3%
           30 |         0.0% |         0.0% |         50.2%
```

With these dials the balloon pays for itself above a 6.25% lift. Even the key chain's +12% would clear that if it's real, and only the +5% skeptic case loses money. The exit balloon adds nothing to today's check.

The 4.8-day half-life needs a warning. It comes from two points in one study with about 32 people per group. The drop over the week was significant, so some decay is real, but with groups that small the half-life could be anywhere from no lasting effect to a couple of months. I use it to show the shape, not as an estimate.

The third table cuts both ways. With one store per group and no real effect at all, a gap of 25% or more still shows up about 16% of the time. But with 8 stores per group, which is what the firm's deck reports for the series, it shows up 0.1% of the time. So if the balloon test really used 8 restaurants a side and the two groups were comparable, chance alone is a poor explanation, at least with my 15% store-to-store spread. I can't see how the restaurants were picked or assigned, or whether there was a before-period to compare against. I also don't know how many families were counted. The deck reports everything in "pp", which doesn't make sense as a percentage-point gain on a check total, so I read it as a percent increase. To try the model on a different business, change `BASE_CHECK`, `BALLOON_COST`, `FAMILIES_PER_DAY` and `FOOD_MARGIN` at the top of the file.

## Assumptions

| Parameter | Value | Anchored to |
|---|---|---|
| Avg family check | $12.00 | Illustrative guess |
| Balloon cost | $0.15 | Illustrative guess |
| Balloons per family | 1.5 | Illustrative guess |
| Family visits per store/day | 120 | Illustrative guess |
| Margin on extra food | 30% | Illustrative guess |
| Lift: +25% | 0.25 | Martin & Mankin via Cialdini [1] and the firm's deck [9] (no error bars) |
| Lift: +24% / +12% | 10.41/8.39, 9.39/8.39 | Friedman & Rahman 2011 [5]; the +12% was not significant |
| Lift: +5% | 0.05 | Illustrative skeptic case |
| Compliance now / 1 week / none | 93.8% / 75.8% / 65.6% | Burger et al. 1997 [8], about 32 people per group |
| Exponential decay | n/a | Modeling choice; two data points can't confirm the shape |
| Stores per arm in the real test | 8 (series) | Influence at Work deck [9]; unclear for the balloon arm |
| Store-to-store spread | 15% | Illustrative guess |
| Family-to-family spread | 60% | Illustrative guess |
| Families per store in test | 300 | Illustrative guess |

## Using it in a dog daycare

Most daycares already give things away, but usually after the sale: a treat bag once someone signs up, or a free bath after they buy a 20-day pack. If the evidence above carries over, the same gift would do more while the owner is still deciding. The clearest moment is the trial day. Send the dog home clean, with a photo and a couple of lines about how its day went, before anyone brings up prices. Cialdini's line about a gift to the child being a gift to the parent should work for dog owners too.

The second moment is when a pack is about to run out. If the pull of a gift fades anywhere near as fast as the Burger data suggest, a free nail trim a month before renewal is probably wasted. I'd do it at pickup the week the pack runs low, right before asking if they want another one. It has to feel like it's for the dog, though. If owners start reading it as a sales move it can backfire, for the reason given above.

One daycare can't split its locations the way McDonald's did, so I'd alternate by period instead. A few weeks of giving first, then a few weeks the usual way, repeated for two or three months. As the store simulation shows, one good week on its own could easily be luck.

## What I'd still want to know

The obvious gap is the McDonald's data itself, for the reasons I gave after the store simulation. Beyond that, none of the studies above followed customers over time, so I can't say whether exit gifts pay off later through return visits, or whether a balloon handed out on every visit for months keeps working. I'd also like to separate reciprocity from a simpler explanation, that a happy kid with a balloon lets the parent stay longer and order more.

For planning in a real business I'd use the one field study with a significant result (about +24% for the yogurt gift at the door) as an optimistic case and something well below it as the base case, and I'd spread the test across many stores or many weeks, with random assignment and a before-period to compare against.

## Sources

1. [Cialdini, R. *Influence, New and Expanded* (Harper Business, 2021)](https://www.harpercollins.com/products/influence-new-and-expanded-robert-b-cialdini): chapter 2 tells the balloon study and credits Martin and Mankin.
2. [The Investor's Podcast: Cialdini interview](https://www.theinvestorspodcast.com/millennial-investing/buffett-munger-influence-book/): Cialdini describes the test, the 25% check and the coffee detail.
3. [Claremont McKenna senior thesis on alcohol and tobacco marketing](https://scholarship.claremont.edu/cgi/viewcontent.cgi?article=4226&context=cmc_theses): cites the study as Martin & Mankin (2020), an Influence at Work web page.
4. [Gouldner, A. W. (1960). The norm of reciprocity. *American Sociological Review*](https://doi.org/10.2307/2092623): the classic statement of the norm.
5. [Friedman, H. H., & Rahman, A. (2011). Gifts-upon-entry and appreciatory comments. *International Journal of Marketing Studies*](https://doi.org/10.5539/ijms.v3n3p161): fast-food field experiment, 300 customers.
6. [Strohmetz, D. B., Rind, B., Fisher, R., & Lynn, M. (2002). Sweetening the till. *Journal of Applied Social Psychology*](https://doi.org/10.1111/j.1559-1816.2002.tb00216.x): candy with the check and tipping.
7. [Regan, D. T. (1971). Effects of a favor and liking on compliance. *Journal of Experimental Social Psychology*](https://doi.org/10.1016/0022-1031%2871%2990025-4): the soft drink and raffle ticket study.
8. [Burger, J. M., Horita, M., Kinoshita, L., Roberts, K., & Vera, C. (1997). Effects of time on the norm of reciprocity. *Basic and Applied Social Psychology*](https://doi.org/10.1207/s15324834basp1901_7): reciprocity fades within a week.
9. [Influence at Work, "Persuasion Pilots: McDonald's / Arcos Dorados" (slide deck, 2020)](https://www.influenceatwork.com/wp-content/uploads/2020/03/Persuasion-Pilots-McDonalds-Arcos-Dorados-INFLUENCE-AT-WORKpdf.pdf): 16 restaurants (8 treatment, 8 control) in Colombia and Brazil; balloon result shown as +25 and +20 "pp".

Started from a reel claiming McDonald's gave kids balloons before vs. after their visit and the "before" group spent more, November 18, 2026.
