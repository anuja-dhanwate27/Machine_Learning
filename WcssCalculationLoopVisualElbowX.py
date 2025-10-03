from sklearn.cluster import KMeans
import numpy as np
import numpy as np
import matplotlib.pyplot as plt


def main():
    print("Code to demonstrate the concept of WCSS in KMEANS")
    x = np.array([[1,2],[1,4],[1,0],[1,3],[5,2],[5,6],[5,1],[5,5],[10,2],[10,4],[10,0],[10,3]])
    WCSS =[]



    for K in range(1,13):
        model = KMeans(n_clusters=K, init='k-means++', n_init=10 ,random_state=42)
        model.fit(x)
        print(model.inertia_) #WCSS
        WCSS.append(model.inertia_)
    plt.plot(range(1,13),WCSS,marker='o')
    plt.title("Elbow method for KMeans")
    plt.xlabel("Number of K")
    plt.ylabel("Within cluster sum of square")
    plt.grid(True)
    plt.show()






if __name__=="__main__":
    main()
