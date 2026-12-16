# Store Customer Segmentation

**Grouping retail stores by customer purchasing behaviour with K-means and hierarchical clustering.**

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-clustering-F7931E?logo=scikitlearn&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-notebook-F37626?logo=jupyter&logoColor=white)

![K-means and hierarchical clusters projected with PCA](docs/clusters.png)

## Results

| Method | Silhouette (higher is better) | Davies-Bouldin (lower is better) | Calinski-Harabasz (higher is better) |
|---|---|---|---|
| K-means | 0.428 | 0.858 | 182.9 |
| Hierarchical | 0.428 | 0.845 | 175.3 |

Two segments came out of 150 stores:

| Segment | Stores | Average basket | Average sales |
|---|---|---|---|
| 0 | 70 | $171.01 | $10.44M |
| 1 | 80 | $185.70 | $12.72M |

The two methods agree closely. A silhouette near 0.43 means the segments overlap somewhat: useful for guiding decisions, not a sharp divide.

![Basket size by segment](docs/basket-by-cluster.png)

## Pipeline

Exploration → cleaning and scaling → train/test split → choose *k* by silhouette → cluster → evaluate → visualise.

## Run it

```bash
pip install -r requirements.txt notebook
jupyter notebook store_segmentation.ipynb
```

The dataset is not included. Put `StoresData.xlsx` (sheet `Stores-Data`) beside the notebook.
