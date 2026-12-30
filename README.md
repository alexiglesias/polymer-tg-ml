# Predicting polymer Tg with machine learning

Learning project: predict the glass transition temperature (Tg)
of polymers from their chemical structure.

**Status:** in progress. Data exploration and descriptors done. The next step is the model.

## Data
Curated Glass Transition Temperature for Polymers (v4), Kunchapu and Jablonka.
DOI: 10.5281/zenodo.15210035. Licence: CC BY 4.0.
7,367 polymers with experimental Tg. File renamed to `data/tg.csv`.

## First findings
- The fraction of rotatable bonds has the strongest correlation with Tg (-0.75).
- 96% of the polymers have a single Tg measurement.

## Run
    pip install -r requirements.txt
    python 03_features.py