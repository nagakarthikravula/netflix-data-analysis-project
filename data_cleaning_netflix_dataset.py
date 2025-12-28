# %%
import pandas as pd
import numpy as np

# %%
#Loading CSV file
df = pd.read_csv(r'D:\data-analyst-internship-project\netflix_titles.csv',lineterminator='\n')
af = df
print(af)

# %%
#Cleaning column'show_id'

#check duplicates
shid_dup = af[af['show_id'].duplicated()]
print(shid_dup)
#if found any duplicates
#df.drop_duplicates(subset=['A'], keep='first', inplace=True)
#returning unique columns to check length matches row count
print(len(af['show_id'].str[1:].astype(int).unique()))
#duplicates using group by
print(af.groupby('show_id').size())


#check id ranges
af.loc[af['show_id'].str[1:].astype(int)>8807]



# %%
#cleaning 'type' column

print(af['type'].isnull().sum())
af.groupby('type').size()

# %%
#duplicate values to check duplicates for all fields
print(af.loc[af.duplicated()== False].count())

af.columns = af.columns.str.capitalize()
af.columns

# %%
#handling 'title'

#duplicate values to check title
print(af.loc[af.duplicated()== False,'Title'].count())
#2nd way to check uniqueness for 'title' field
print(len(af['Title'].unique()))

#checking null values for all fields
print(af.isnull().sum())
#checking null value count for 'title'
print(af['Title'].isnull().sum())


af['Title'] = af['Title'].str.title()
af['Title'] = af['Title'].str.strip()



# %%
#handling 'director' field

#removing dupliates of 'director' and 'title' combo fields
print((af.loc[af[['Title','Director']].duplicated(keep= False),['Director','Title']]))


af.drop_duplicates(subset=['Title','Director'], keep='first',inplace=True)

# print(sd.loc[(sd['Director']=='Ozan Açıktan') & (sd['Title'] == 'Consequences'),['Director','Title']])
print(len(af[['Director','Title']]))


#Cannot replace null values in director's field

#trimming
af['Director'] = af['Director'].str.strip()

#finding multiple directors for one content
m = af['Director'].str.contains(r',',regex=True,na=False)
print(af.loc[m,'Director'])

af['Director'] = af['Director'].str.split(',')
print('*'*10)
af = af.explode('Director')
print(af.loc[m,'Director'])

af['Director'] = af['Director'].str.strip()

af.drop_duplicates(subset=['Title','Director'], keep='first',inplace=True)




# %%
#handling 'cast' field
af['Cast'] = af['Cast'].str.split(',')
af = af.explode('Cast')
af['Cast'] = af['Cast'].str.strip()
af

# %%
# #Handling 'Country' field
af[['Director','Cast','Country']].isna().all(axis=1).sum()


af['Country'] = af['Country'].str.split(',')

af = af.explode('Country')

 
af['Country'] = af['Country'].str.strip()



# af.dropna(subset=['Country'],inplace=True)
gp = af.groupby('Country')['Show_id'].count()

gp




# %%
pd.set_option('display.max_rows', None)

af.head(2)

# %%
#Handling date_added field

#enriching field to add new field of extracting 'year' from 'date_added'
af['Date_added_Year'] = (
    af['Date_added'].str.split(',').str[1].str.strip().astype('Int64')
)
# af.loc[af['Date_added_Year']]
# af['Date_added_Year'].head(10)

af = af[af['Release_year'] <= af['Date_added_Year']]
wrn = af[af['Release_year']>af['Date_added_Year']]

len(wrn)

af.groupby(['Date_added_Year']).count()

# %%
#Handling 'Rating' Field
print(af.groupby(['Rating']).count())

af = af[~af['Rating'].isin(['66 min', '74 min', '84 min'])]


# %%
print(af.sample(10))


# %%
#Handling 'listed in' field

af['Listed_in'] = af['Listed_in'].str.split(',')

af = af.explode('Listed_in')

af['Listed_in'] = af['Listed_in'].str.strip()

# %%
len(af['Listed_in'])

# %%
af.to_csv("Netflix_Cleaned_DataSet.csv",index=False,na_rep='NaN')


