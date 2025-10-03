import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def MarvellousPredictor():
    x =[1,2,3,4,5]
    y =[2,3,4,5,2]
    print("values of independent variable:",x)
    print("values of dependent variable:",y)

    mean_x = np.mean(x)
    mean_y = np.mean(y)

    print("Xmean is:",mean_x)
    print("Ymean is :",mean_y)

    n = len(x)

    numerator = 0
    denomenator = 0
    # y = mX+c
    for i in range(n):
        numerator = numerator +(x[i]-mean_x)*(y[i]-mean_y)
        denomenator = denomenator +(x[i]-mean_x)**2

    m = numerator / denomenator
    print("slop of line in m is:",m)

    c = mean_y - (m*mean_x)
    print("y intercept of line is :",c)
    


def main():
    MarvellousPredictor()

if __name__ == "__main__":
    main()

