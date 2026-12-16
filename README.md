# Store Customer Segmentation

**A data-mining study of 150 retail stores, including a re-check that overturned its first conclusion.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)

![K-means and hierarchical clusters projected with PCA](docs/clusters.png)

## Question

Do the stores fall into distinct groups, and what separates them? The answer can guide stocking, promotion and staffing per group.

## Pipeline

```mermaid
flowchart TB
    A[Load data] --> B[Explore]
    B --> C[Impute and encode]
    C --> D[Scale]
    D --> E[Choose k]
    E --> F[K-means and<br/>hierarchical]
    F --> G[Evaluate]
    G --> H[Profile and visualise]
```

1. **Data:** store records with sales, gross profit, wages, staffing, trading hours, advertising spend, competition, manager attributes, location and average basket value.
2. **Cleaning:** missing numbers filled with the mean and missing categories with the mode (this dataset had none).
3. **Encoding and scaling:** label encoding for categories, then standard scaling; 28 model features.
4. **Clustering:** K-means and agglomerative clustering, with the 2014 basket value included.
5. **Visualisation:** PCA projection, correlation heatmap and basket size per segment.

## Choosing the number of clusters

| k | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| Silhouette | **0.428** | 0.330 | 0.228 | 0.197 | 0.151 | 0.158 | 0.160 | 0.143 | 0.137 |

Two clusters is clearly best.

## Results

| Method | Silhouette ↑ | Davies-Bouldin ↓ | Calinski-Harabasz ↑ |
|---|---|---|---|
| K-means | 0.428 | 0.858 | 182.9 |
| Hierarchical | 0.428 | 0.845 | 175.3 |

| Segment | Stores | Average basket | Average sales |
|---|---|---|---|
| 0 | 70 | $171.01 | $10.44M |
| 1 | 80 | $185.70 | $12.72M |

![Basket size by segment](docs/basket-by-cluster.png)

## Important: what these segments really are

Re-checking the notebook showed that the two segments are **exactly a split by average basket size**. The basket column was added back without scaling, so its values in dollars outweighed the other 27 features, which had no measurable effect.

| Version | Silhouette | Match with a basket-only split |
|---|---|---|
| Basket left in dollars (as in the notebook) | 0.47 | 1.00 (identical) |
| Basket scaled like every other column | 0.15 | 0.03 (unrelated) |

So the honest conclusion is: stores split cleanly by basket size, but **on all their attributes together they do not form clear groups**. Two algorithms agreeing did not catch this, because both received the same unscaled column. `scaling_check.py` reproduces the table (it also drops the duplicated category columns). The notebook is kept as submitted.

## Run it

```bash
git clone https://github.com/mohamedojaheen/store-customer-segmentation.git
cd store-customer-segmentation
pip install -r requirements.txt notebook
jupyter notebook store_segmentation.ipynb
python scaling_check.py
```

The course dataset is not included. Put `StoresData.xlsx` (sheet `Stores-Data`) beside the notebook.

## Limitations and next steps

- The notebook's feature table also encodes some categories twice.
- A train/test split adds little to unsupervised clustering; stability across resamples would say more.
- Next: scale everything, try mixed-type methods such as k-prototypes, and report when no structure is found.
