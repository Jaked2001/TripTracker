import pandas as pd
from graph import flights_graph

def readFile(filePath):
    with open(filePath, 'r') as file:
        df = pd.read_csv(file)
        #print(df.head())
    return df



flights_graph(df)