# Mental Health Text Classification

Reproducible analysis of mental health text classification using machine learning and deep learning. The project classifies text into four categories: Anxiety, Depression, Normal, and Suicidal.

This project reproduces the analysis from the original Kaggle notebook while preserving its original preprocessing and modeling workflow.

**Author:** Hafis Hendriansyah

## Source

Original notebook: [Mental Health Text Classification Analysis](https://www.kaggle.com/code/vedikagupta0/mental-health-text-classification-analysis) by vedikagupta0.

## Reproduce the analysis

**Requirements:** Git, Pixi, and an internet connection.

```bash
git clone https://github.com/HafisHendriansyah/mental-health-reproducible.git
cd mental-health-reproducible
pixi install
pixi run jupyter lab
```

Open `notebooks/mental-health-text-classification-analysis.ipynb` and run the notebook cells in order.

## Dataset

Three datasets are included in `data/raw/`:

| File | Rows | Columns |
|---|---:|---:|
| `mental_heath_unbanlanced.csv` | 49,612 | 3 |
| `mental_health_combined_test.csv` | 992 | 2 |
| `mental_heath_feature_engineered-selected-columns.csv` | 49,612 | 10 |

Source: [Kaggle – Mental Health Text Classification Analysis](https://www.kaggle.com/code/vedikagupta0/mental-health-text-classification-analysis).

License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Verify dataset integrity:

```bash
sha256sum -c data/raw/SHA256SUMS
```

## Analysis

The original notebook includes:

- Exploratory data analysis.
- Text preprocessing and tokenization.
- Feature extraction.
- Machine learning: Logistic Regression, Random Forest, and XGBoost.
- Deep learning using recurrent neural networks.
- Model evaluation and comparison.

## Environment

The project uses Pixi to manage its computational environment.

Main dependencies: Python 3.11, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, NLTK, XGBoost, PyTorch, and JupyterLab.

Dependency specifications are available in `pixi.toml` and `pixi.lock`.

## Repository contents

```text
mental-health-reproducible/
├── data/
│   └── raw/
├── notebooks/
│   └── mental-health-text-classification-analysis.ipynb
├── .gitattributes
├── .gitignore
├── pixi.lock
├── pixi.toml
└── README.md
```

## License and Citation

The dataset is attributed to vedikagupta0 and distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Original notebook:

vedikagupta0. *Mental Health Text Classification Analysis*. Kaggle.

https://www.kaggle.com/code/vedikagupta0/mental-health-text-classification-analysis
