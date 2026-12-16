"""Unsupervised learning: standardized features, PCA and cluster diagnostics.

The original RFM project implements K-means/PCA from scratch. This
example uses library estimators and demonstrates how to transform
unseen rows with the fitted preprocessing. Cluster IDs are not rankings.
"""
import numpy as np
from sklearn.cluster import KMeans, DBSCAN
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

def main():
    rng = np.random.default_rng(27)
    centers = np.array([[-4.,-3.,-2.],[0.,4.,2.],[4.,-2.,3.]])
    raw = np.vstack([center+rng.normal(scale=.25,size=(40,3)) for center in centers])
    raw[:,0] *= 100
    scaler = StandardScaler().fit(raw)
    x = scaler.transform(raw)
    pca = PCA(n_components=2).fit(x)
    projected = pca.transform(x)
    assert projected.shape == (120,2)
    assert 0 < pca.explained_variance_ratio_.sum() <= 1+1e-12
    scores = {}
    for k in (2,3,4):
        fitted = KMeans(n_clusters=k,n_init=10,random_state=42).fit(x)
        scores[k] = silhouette_score(x,fitted.labels_)
    chosen = max(scores,key=scores.get)
    model = KMeans(n_clusters=chosen,n_init=10,random_state=42).fit(x)
    assert model.predict(scaler.transform(raw[:2])).shape == (2,)
    density = DBSCAN(eps=.4,min_samples=5).fit_predict(x)
    # -1 is noise, not a regular cluster; density is illustrative.
    assert len(density)==len(x) and np.all(density>=-1)
    print("Silhouette:",{k:round(v,3) for k,v in scores.items()},"selected k:",chosen)
    print("PCA, K-means and DBSCAN checks passed")

if __name__ == "__main__":
    main()
