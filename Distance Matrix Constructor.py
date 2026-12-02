import pandas as pd
from sklearn.metrics.pairwise import euclidean_distances

final_df = pd.read_csv('Suite E.csv')
shares = final_df.loc[:, 'Education_Share' : 'Other_Share']

distances = euclidean_distances(shares)
distance_df = pd.DataFrame(distances, index=final_df['Loaded Campus'], columns=final_df['Loaded Campus'])


distance_df.to_csv('Distance Matrix.csv')
