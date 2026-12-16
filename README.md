# Store Customer Segmentation

**An end-to-end data-mining study that groups 150 retail stores by purchasing behaviour.**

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

**Reading it:** the second segment sells more and has larger baskets. Two different algorithms agreeing is good evidence the split is real, while a silhouette near 0.43 means the edge between groups is soft.

## Run it

```bash
git clone https://github.com/mohamedojaheen/store-customer-segmentation.git
cd store-customer-segmentation
pip install -r requirements.txt notebook
jupyter notebook store_segmentation.ipynb
```

The course dataset is not included. Put `StoresData.xlsx` (sheet `Stores-Data`) beside the notebook.

## Limitations and next steps

- Some categories end up encoded twice, which over-weights them. Dropping the duplicates is the first fix.
- A train/test split adds little to unsupervised clustering; stability across resamples would say more.
- Next: compare Gaussian mixtures and DBSCAN, and explain segments with per-feature contributions.
