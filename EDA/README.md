# Exploratory Data Analysis - Penguins

CodeAlpha Data Analytics Internship

I explored the Palmer Penguins dataset (344 rows) from the seaborn-data repository.

## Questions
1. How are the three species different?
2. Are males heavier than females?
3. Does flipper length increase with body mass?

## What I found
- Some values were missing (mostly sex), so I removed those rows. 333 were left.
- Gentoo penguins are clearly the heaviest, with the longest flippers.
- Males are heavier on average (4546 g vs 3862 g). The t-test p-value is far below 0.05.
- Flipper length and body mass are strongly related (correlation 0.87).

## Run
    pip install -r requirements.txt
    python eda.py
