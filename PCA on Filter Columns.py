import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

df = pd.read_csv('Suite E.csv')

features = df.loc[:, 'Total_Obligations':'Largest_ALN_Share']

standardized = StandardScaler().fit_transform(features)

pca = PCA()
pca.fit(standardized)

directions = pd.DataFrame(
    pca.components_,
    columns=features.columns
)

print(directions.to_string())
print(pca.explained_variance_ratio_ * 100)