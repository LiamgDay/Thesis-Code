import pandas as pd

df = pd.read_csv("CSU Federal Grant Data.csv")

df2 = df.groupby('Loaded Campus')

final_df = pd.DataFrame()
final_df['Total_Obligations'] = df2['Obligations'].sum()
final_df['Total_Number_of_Grants'] = df2.size()
final_df['Median_Grant_Obligations'] = df2['Obligations'].median()
final_df['Maximum_grant_Obligations'] = df2['Obligations'].max()
final_df['Number_of_Distinct_ALN'] = df2['Assisted Listing'].nunique()

aln_totals = df.groupby(['Loaded Campus', 'Assisted Listing'])['Obligations'].sum()
largest_aln = aln_totals.groupby('Loaded Campus').max()
final_df['Largest_ALN_Share'] = largest_aln/final_df['Total_Obligations'] * 100




