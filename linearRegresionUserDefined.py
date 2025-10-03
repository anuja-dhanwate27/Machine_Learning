import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def MarvellousPredictor():
    x= [1,2,3,4,5]
    y = [3,4,2,4,5]
    print("values of independent variable:",x)
    print("values of dependent variable:",y)

   

    Xsum = 0
    Ysum = 0

    for i in range(len(x)):
        Xsum = Xsum +x[i]
        Ysum = Ysum +y[i]

    mean_x = Xsum/len(x)
    mean_y = Ysum/len(y)

    print("XMEAN is :"+mean_x)
    print("Y_MEAN is:"+mean_y)
    


def main():
    MarvellousPredictor()


if __name__ =="__main__":
    main()