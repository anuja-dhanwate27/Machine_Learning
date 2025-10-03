from sklearn.cluster import KMeans
import numpy as np


def main():
    print("Code to demonstrate the concept of WCSS in KMEANS")
    x = np.array([[1,2],[1,4],[1,0],[1,3],[10,2],[10,4],[10,0],[10,3]])

    for K in range(1,9):
        model = KMeans(n_clusters=K, init='k-means++', n_init=10 ,random_state=42)
        model.fit(x)
        print(model.inertia_) #WCSS






if __name__=="__main__":
    main()
