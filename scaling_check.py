"""Re-check of the notebook's clustering: what happens when every column is on the same scale?

Usage: python scaling_check.py   (needs StoresData.xlsx beside it)
"""
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.preprocessing import StandardScaler

BASKET = "Basket:2014"


def two_clusters(frame):
    return KMeans(n_clusters=2, random_state=42, n_init=10).fit_predict(frame)


def main():
    data = pd.read_excel("StoresData.xlsx", sheet_name="Stores-Data")
    data = data.fillna(data.mean(numeric_only=True))
    for column in data.select_dtypes(include="object"):
        data[column] = data[column].astype("category").cat.codes

    # Each store attribute once: the numeric "(Num)" copy duplicates the text column.
    features = data.drop(columns=["Store No.", "Basket:2013", BASKET])
    features = features.drop(columns=[c for c in ("State", "Sundays", "Mng-Sex", "HomeDel", "Location")
                                      if c in features.columns])
    scaled = pd.DataFrame(StandardScaler().fit_transform(features), columns=features.columns)
    basket_only = two_clusters(data[[BASKET]])

    for label, basket in (("Basket left in dollars", data[BASKET]),
                          ("Basket scaled like the rest", (data[BASKET] - data[BASKET].mean()) / data[BASKET].std())):
        frame = scaled.assign(**{BASKET: basket})
        labels = two_clusters(frame)
        print(f"{label:<30} silhouette={silhouette_score(frame, labels):.3f}  "
              f"match with basket-only split={adjusted_rand_score(basket_only, labels):.2f}")


if __name__ == "__main__":
    main()
