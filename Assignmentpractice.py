import pandas as pd
import numpy as np

data = {'Name':['Amit','Sagar','pooja'],
            'Math':[85,90,78],
            'science':[92,88,80],
            'English':[75,85,82]
            }
df = pd.DataFrame(data)
print("Shape:",df.shape)
print("Columns:",df.columns)
print("Datatypes :",df.dtypes)

