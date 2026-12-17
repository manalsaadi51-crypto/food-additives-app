# Ce que tu manges vraiment

A Streamlit app about food additives and the **cocktail effect**: what happens when you eat several additives together, even if each one is "allowed" on its own.

You type E-numbers (`E102, E211`) or pick a real product (Coca-Cola, Nutella, Haribo...). The app scores your exposure using a dictionary I built from EFSA opinions and IARC classifications, groups the health concerns linked to each additive, and highlights the combinations that show up together.

The interface is in French.

## Pages

- **Cocktail simulator** (`app.py`): enter additives or a product and get your combined score, the concerns by category, and charts.
- **Explorer** (`pages/1_Explorer.py`): browse every additive in the dataset and filter it by health concern, danger level and type (colorant, preservative, emulsifier...).

## Run it

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Stack

Python · Streamlit · pandas · Plotly

## Limits

The scores are my own reading of public sources, not a medical tool. Most additive combinations have never been studied together, and that's the reason this project exists.
