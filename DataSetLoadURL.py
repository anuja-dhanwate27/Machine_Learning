import pandas as pd

def main():
    url = "http://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data"
    header = ['sepal_lenght','sepal_width','petal_lenght','petal_width','class']
    dataset = pd.read_csv(url,names=header)
    print(dataset.head)

if __name__ =="__main__":
    main()