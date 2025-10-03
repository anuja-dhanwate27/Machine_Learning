import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def MarvellousPredictor():
    x= [1,2,3,4,5]
    y = [3,4,2,4,5]
    print("values of independent variable:",x)
    print("values of dependent variable:",y)

   

    mean_x = np.mean(x)
    mean_y = np.mean(y)

    
    print("XMEAN is :",mean_x)
    print("Y_MEAN is:",mean_y)

    n = len(x)

    numerator = 0
    denomenator = 0

    # y = mX+c
    for i in range(n):
        numerator = numerator +(x[i]-mean_x)*(y[i]-mean_y)
        denomenator = denomenator +(x[i]-mean_x)**2

    m = numerator / denomenator
    print("Slop of line in m is:"+m)

    c = mean_y - (m*mean_x)

    print("y intercept of line is:",c)
    x = np.linespace(1,6,n)

    y = c + m* x
    plt.plot(x,y,color = 'g',label = "Reression Line")
    plt.scatter(x,y,color ='r',label = "scatter plot")

    plt.xlabel("X:Independent variable")
    plt.ylabel("Y:Dependent variable")
    plt.legend
    plt.show()
    
    


def main():
    MarvellousPredictor()


if __name__ =="__main__":
    main()