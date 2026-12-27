# Roman Urdu Text Cleaner

A small Python tool that cleans Roman Urdu / mixed Urdu-English text
so it can be used for sentiment analysis, chatbots and other NLP tasks.

## What it does
- Lowercases text
- Removes links, mentions and punctuation
- Converts hashtags to plain words
- Fixes repeated letters (`bohattt` -> `boohat`)
- Normalises common Roman Urdu spelling variants
  (`nhi`/`nai` -> `nahi`, `boht`/`bht` -> `bohat`, `kia` -> `kya`)

## Run it
```bash
python cleaner.py
```

## Example
Input:  `Mujhy nhi pta k kia krna hai... @friend #help`
Output: `mujhe nahi pta k kya karna hai help`

## Why
Roman Urdu has no fixed spelling, so the same word appears in many
forms. Cleaning and normalising text is the first step before any
Urdu NLP model — including my
[Roman Urdu Sentiment Analysis](https://github.com/jamshaidrasool219/roman-urdu-sentiment-analysis) project.

Built by Muhammad Jamshaid Rasool, ADP in AI, UET Model Town, Lahore.
