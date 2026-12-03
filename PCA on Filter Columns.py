import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv('Suite E.csv')

features = df.loc[:, 'Total_Obligations':'Largest_ALN_Share']

standardized = StandardScaler().fit_transform(features)

pca = PCA()
pca.fit(standardized) # calculates PCs

"""print(pca.components_) #e-vects
print(pca.explained_variance_) #e-vals
print(pca.explained_variance_ratio_) #percent of retained variance, 95% standard ?"""

pca = PCA(n_components=1)
scores = pca.fit_transform(standardized)

print(scores)

plt.scatter(scores[:, 0], np.zeros(len(scores)))
plt.xlabel('PC1')
plt.yticks([])
plt.show()
