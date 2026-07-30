import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data.csv')

# Data cleaning
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
# print(df.columns.tolist())          

# Numerical columns cleaning
df['price'] = df['price'].astype('str').str.replace(",","").astype(int)
df['area'] = df['area'].astype('str').str.replace(",","").astype(int)
df['rate_per_sqft'] = df['rate_per_sqft'].astype('str').str.replace(",","").astype(int)


# categorical columns cleaning
df['status'] = df['status'].str.strip().str.lower()
df['rera_approval']=df['rera_approval'].str.strip().str.lower().map({'approved by rera' :True, 'not approved by rera' :False})
df['flat_type']=df['flat_type'].str.strip().str.lower()

df = df.drop_duplicates()

print(df)
print(df.info())

# Question 1: Which is the costliest flat in dataset?

costliest_flat = df.loc[df['price'].idxmax()]
'''
Let's write this outputas a sentence:

price                                  1226300000
status                              ready to move
area                                        16500
rate_per_sqft                               74323
property_type    6 BHK Apartment in DLF Camellias
locality                                Sector 42
builder_name                    Provident Capital
rera_approval                               False
bhk_count                                       6
socity                              DLF Camellias
company_name                                  DLF
flat_type                               apartment

'''
print(f"The costliest flat is a {costliest_flat['bhk_count']} Bhk flat in {costliest_flat['locality']} priced at {costliest_flat['price']/10000000} crores in {costliest_flat["socity"]} socity.")



# Question 2: Which locality has the highest average price ?

highest_avg_price_locality = df.groupby('locality')['price'].mean().idxmax()
print(f"The locality with the highest average price is {highest_avg_price_locality}")

print(df.groupby('locality')['price'].mean().sort_values(ascending=False).head(25))



# Question 3: Which locality has the highest average price per sqft?

highest_rate_locality = df.groupby('locality')['rate_per_sqft'].mean().idxmax()
print(f"The locality with the highest rate per square foot is {highest_rate_locality}")



#Question 4: Do ready-to-move cost more than under-construction properties?

ready_to_move_avg_price = df[df['status'] == 'ready to move']['price'].mean()
under_construction_avg_price = df[df['status'] == 'under construction']['price'].mean()

if ready_to_move_avg_price > under_construction_avg_price:
    print("Ready-to-move properties cost more on average than under-construction properties.")
else:
    print("Under-construction properties cost more on average than ready-to-move properties.")



# Question 5: Do RERA approved properties command a price premium?

rera_approved_avg_price = df[df['rera_approval'] == True]['price'].mean()
rera_not_approved_avg_price = df[df['rera_approval'] == False]['price'].mean()


if rera_approved_avg_price > rera_not_approved_avg_price:
    print("RERA-approved properties command a price premium.")
else:
    print("RERA-approved properties do not command a price premium.")



# Question 6: How does the area impact price?

sns.scatterplot(data=df, x='area', y='price')
plt.show()



# Question 7: Which Bhk configuration is most expensive based on rate per square foot?

most_expensive_Bhk = df.groupby('flat_type')['rate_per_sqft'].mean().idxmax()
print(f"The most expensive Bhk configuration is {most_expensive_Bhk} Bhk")


# Question 8: Which property type is the costliest?

costliest_property_type =df.groupby('property_type')['price'].mean().idxmax()
print(f"The most costliest property type is {costliest_property_type}.")


# Question 9: Do certain builders price higher?
print(df.groupby('company_name')['rate_per_sqft'].mean().sort_values(ascending=False).head(10))


# Question 10: Are larger homes more expensive per sqft?

sns.scatterplot(data=df, x='area', y='rate_per_sqft')
plt.show()