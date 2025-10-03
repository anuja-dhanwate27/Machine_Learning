#  A,B,C,D
# X:1,2,3,6
# Y:2,3,1,5
# R,R,B,B

import numpy as np
import math

def EucDistance(p1,p2):
    Ans = math.sqrt((p1['x']-p2['x'])**2 +(p1['y']-p2['y'])**2)


def MarvellousKNN():
    line = "-"*50
    data = [{'point':'A', 'x':1,'y':2,'label':'Red'},
            {'point':'B', 'x':2,'y':3,'label':'Red'},
            {'point':'C', 'x':3,'y':1,'label':'Blue'},
            {'point':'D', 'x':6,'y':5,'label':'Blue'}]
                
    print(line)
    print("Trainnin data set:")
    print(line)

    for i in data:
      print(i)
    print(line)

    new_point ={'x':3,'y':3}

    for d in data:
        d['distance']=EucDistance(d,new_point)

    print(line)
    print("calculated Distances are:")
    print(line)

    for d in data:
        print(d)

    print(line)

    #sort by distance

    sorted_data = sorted(data,key= lambda item : item['distance'])
    print(line)
    print("sorted data is:")    
    print(line)

    for d in sorted_data:
        print(d)

    print(line)

    k = 3
    nearest = sorted_data[:k]
    print(line)
    print("sorted 3 element are:")
    for d in data:
        print(d)
    print(line)

    # voting 
    votes ={}
    for neighbour in nearest:
        label = neighbour['label']
        votes[label] = votes.get(label,0)+1

    print(line)
    print("result of the voting:")
    print(line)

    for d in votes:
        print("Name:",d, "value:",votes[d])
    print(line)

    predicted_class = max(votes , key=votes.get)

    print("predicted class for point (3,3) is",predicted_class)





    


def main():
    print("Demonstration of knn algorithm")
    MarvellousKNN()


if __name__ =="__main__":
    main()
