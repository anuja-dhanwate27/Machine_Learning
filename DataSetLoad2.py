from sklearn.datasets import load_iris



def main():
    dataset = load_iris()
    Line ="_"*30
    print("Element from the dataset are:")
    for i in range(len(dataset.target)):
        print("ID %d, fetures %s,label :%s" %(i,dataset.data[i],dataset.target[i]))
    print(Line)


if __name__ =="__main__":
    main()
