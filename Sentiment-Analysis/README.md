# Sentiment Analysis - Amazon Reviews

CodeAlpha Data Analytics Internship

I used VADER (a lexicon based tool) to mark 1000 Amazon phone accessory reviews as positive, negative or neutral.

Data: Sentiment Labelled Sentences (UCI Machine Learning Repository).

## Results
- Positive: 497, Negative: 280, Neutral: 223
- Accuracy is 69.3% if neutral counts as wrong (the data has only positive and negative labels).
- Accuracy on the reviews not marked neutral is 89.2%.

## Limitations
VADER misses sentences like "I advise EVERYONE DO NOT BE FOOLED!" because it works mainly word by word with some simple rules.

## Use
A seller could read the negative reviews first to find common product problems.

## Run
    pip install -r requirements.txt
    python sentiment.py
