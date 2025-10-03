import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

def main():
    dataset = pd.read_csv("iris.csv")
    X = dataset.iloc[:,[0,1,2,3]].values
    print(X.shape)


    model = KMeans(n_clusters=3, init='k-means++', n_init=10 ,random_state=42)
    y_Kmeans = model.fit_predict(X)

    print("Values of Y_KMeans")
    print(y_Kmeans.shape)
    
    print("cluster of setosa :0")
    for i in range(0,10):
        print(X[i],y_Kmeans[i])

    print("cluster of Versicolor :1")
    for i in range(51,61):
        print(X[i],y_Kmeans[i])

    print("cluster of verginica :2")
    for i in range(101,111):
        print(X[i],y_Kmeans[i])





if __name__=="__main__":
    main()