import pandas as pd

def main():
    dataFrame = pd.read_csv("iris.csv")
    print(dataFrame.head())


if __name__ =="__main__":
    main()