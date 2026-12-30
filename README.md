# Predicting polymer Tg with machine learning

Learning project: predict the glass transition temperature (Tg) of polymers from the structure of their repeat unit, with RDKit and scikit-learn.

![Predicted vs experimental Tg](predicted_vs_real.png)

## Results
Random forest, 200 trees, 6 descriptors.

| Evaluation | Mean absolute error |
|---|---|
| Always predicting the mean (baseline) | 95 K |
| Random forest, 5-fold cross-validation | 35 ± 1 K |
| Random forest, unseen polymer families | 44 ± 6 K |

- Chain flexibility (fraction of rotatable bonds) matters most to the model.
- Adding hydrogen-bond donors and polar surface area cut the test error from 42 to 36 K.

## Limitations
- The error grows for families the model has not seen.
- It overestimates very low Tg and underestimates very high Tg.
- Descriptors only see the repeat unit: no chain length or crystallinity.
- 96% of the polymers have a single measurement, and some look suspicious.

## Data
Curated Glass Transition Temperature for Polymers (v4), Kunchapu and Jablonka.
DOI: 10.5281/zenodo.15210035. Licence: CC BY 4.0.
7,367 polymers with experimental Tg. File renamed to `data/tg.csv`.

## Run
    pip install -r requirements.txt
    python 03_features.py
    python 04_model.py
    python 05_crossval.py
    python 06_results.py

Built as a guided exercise with the help of an AI assistant.