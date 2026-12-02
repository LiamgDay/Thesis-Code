import pandas as pd

df = pd.read_csv("CSU Federal Grant Data.csv")
df['Year'] = pd.to_datetime(df['Period of Performance Start']).dt.year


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

df3 = df.groupby(['Loaded Campus', 'Awarding Agency'])['Obligations'].sum()
education = df3.xs('Department of Education', level = 'Awarding Agency')
final_df['Education_Share'] = ((education / final_df['Total_Obligations']) * 100).fillna(0)

hhs = df3.xs('Department of Health and Human Services', level='Awarding Agency')
final_df['HHS_Share'] = ((hhs / final_df['Total_Obligations']) * 100).fillna(0)

nsf = df3.xs('National Science Foundation', level='Awarding Agency')
final_df['NSF_Share'] = ((nsf / final_df['Total_Obligations']) * 100).fillna(0)

nasa = df3.xs('National Aeronautics and Space Administration', level='Awarding Agency')
final_df['NASA_Share'] = ((nasa / final_df['Total_Obligations']) * 100).fillna(0)

defense = df3.xs('Department of Defense', level='Awarding Agency')
final_df['Defense_Share'] = ((defense / final_df['Total_Obligations']) * 100).fillna(0)

# Agriculture/Environmental
interior = df3.xs('Department of the Interior', level='Awarding Agency')
agriculture = df3.xs('Department of Agriculture', level='Awarding Agency')
epa = df3.xs('Environmental Protection Agency', level='Awarding Agency')

agriculture_environmental = interior.add(agriculture, fill_value=0).add(epa, fill_value=0)
final_df['Agriculture_Environmental_Share'] = ((agriculture_environmental / final_df['Total_Obligations']) * 100).fillna(0)

# Commerce/Economic
sba = df3.xs('Small Business Administration', level='Awarding Agency')
commerce = df3.xs('Department of Commerce', level='Awarding Agency')
treasury = df3.xs('Department of the Treasury', level='Awarding Agency')

commerce_economic = sba.add(commerce, fill_value=0).add(treasury, fill_value=0)
final_df['Commerce_Economic_Share'] = ((commerce_economic / final_df['Total_Obligations']) * 100).fillna(0)

# Transportation/Infrastructure/Housing
transportation = df3.xs('Department of Transportation', level='Awarding Agency')
housing = df3.xs('Department of Housing and Urban Development', level='Awarding Agency')

transportation_infrastructure_housing = transportation.add(housing, fill_value=0)
final_df['Transportation_Infrastructure_Housing_Share'] = ((transportation_infrastructure_housing / final_df['Total_Obligations']) * 100).fillna(0)

# Arts/Humanities
neh = df3.xs('National Endowment for the Humanities', level='Awarding Agency')
nea = df3.xs('National Endowment for the Arts', level='Awarding Agency')
imls = df3.xs('Institute of Museum and Library Services', level='Awarding Agency')
nara = df3.xs('National Archives and Records Administration', level='Awarding Agency')

arts_humanities = neh.add(nea, fill_value=0).add(imls, fill_value=0).add(nara, fill_value=0)
final_df['Arts_Humanities_Share'] = ((arts_humanities / final_df['Total_Obligations']) * 100).fillna(0)

# Other
final_df['Other_Share'] = 100 - (
    final_df['Education_Share']
    + final_df['HHS_Share']
    + final_df['NSF_Share']
    + final_df['NASA_Share']
    + final_df['Defense_Share']
    + final_df['Agriculture_Environmental_Share']
    + final_df['Commerce_Economic_Share']
    + final_df['Transportation_Infrastructure_Housing_Share']
    + final_df['Arts_Humanities_Share']
)

final_df.to_csv('Suite E.csv')
