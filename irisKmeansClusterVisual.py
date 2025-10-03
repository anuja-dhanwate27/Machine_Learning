import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

def main():
    dataset = pd.read_csv("iris.csv")
    X = dataset.iloc[:,[0,1,2,3]].values
   
    WCSS =[]



    for K in range(1,11):
        model = KMeans(n_clusters=K, init='k-means++', n_init=10 ,random_state=42)
        model.fit(X)
        print(model.inertia_) #WCSS
        WCSS.append(model.inertia_)
    plt.plot(range(1,11),WCSS,marker='o')
    plt.title("Elbow method for KMeans")
    plt.xlabel("Number of K")
    plt.ylabel("Within cluster sum of square")
    plt.grid(True)
    plt.show()

    model = KMeans(n_clusters=3, init='k-means++', n_init=10 ,random_state=42)
    y_Kmeans = model.fit_predict(X)
    print("Values of Y_KMeans")
    print(y_Kmeans)

    plt.scatter(X[y_Kmeans == 0,0],X[y_Kmeans == 0,1], s=100 , c='red', label='Setosa')
    plt.scatter(X[y_Kmeans == 1,0],X[y_Kmeans == 1,1], s=100 , c='blue', label='Versicolor')
    plt.scatter(X[y_Kmeans == 2,0],X[y_Kmeans == 2,1], s=100 , c='green', label='Virginica')
    plt.scatter(model.cluster_centers_[:,0],model.cluster_centers_[:,1], s=100,c='yellow',label="centriod")
    plt.legend()
    plt.show()


    



if __name__=="__main__":
    main()