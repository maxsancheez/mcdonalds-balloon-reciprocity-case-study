# balloon_timing.py

Plain Python 3, standard library only. Nothing to install.

```bash
python3 balloon_timing.py
```

It prints three blocks:

1. **Unit economics**: extra revenue and profit per store per day for a few lift scenarios, plus the break-even lift.
2. **Timing curve**: how much reciprocity pull is left at the next purchase, fitted to Burger et al. (1997).
3. **Noise check**: a Monte Carlo of a store-level test (4,000 runs per cell, seed 42) showing how often a 25%+ gap appears by chance.

Every constant at the top of the file is a dial. The ones marked "illustrative" are guesses; swap in your own numbers.
