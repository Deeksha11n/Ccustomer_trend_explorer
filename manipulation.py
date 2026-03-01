import pandas as pd
# alwas check file name even spelling
df = pd.read_csv('customer_shopping_behavior.csv')
# top 5 rows
print(df.head())
df.info()
# summary statistics of numerical coloumn
df. describe(include='all')
# use print func with is null otherwise not showing the null value if any func not showing o/p use print 
print(df.isnull().sum())

# 👉 👉 It replaces missing (null) values in "Review Rating"  👉 With the median rating of that same Category
df['Review Rating'] = df.groupby('Category')['Review Rating'] \
                         .transform(lambda x: x.fillna(x.median()))
print(df.isnull().sum())

df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ','_')
print(df.columns)
df=df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})
print(df.columns)
# create a column age_group
labels = ['Young Adult','Adult','Middle-aged','Senior']
df['age_group'] = pd.qcut(df['age'],q=4, labels = labels)
df[['age','age_group']].head(10)
print("\nColumns:")
print(df.columns)
# Create column purchase_frequency_days

frequency_mapping = {
    'Fortnightly': 14,
    'Weekly': 7,
    'Monthly': 30,
    'Quarterly': 90,
    'Bi-weekly': 14,
    'Annually': 365,
    'Every 3 Months': 90
}

# Map text frequency to number of days
df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)

# Display result
print(df[['purchase_frequency_days', 'frequency_of_purchases']].head())
df[['discount_applied','promo_code_used']].head(10)
print(df[['discount_applied','promo_code_used']].head(10))
(df['discount_applied'] == df['promo_code_used']).all()
df = df.drop('promo_code_used',axis=1)
print(df.columns)
# Save cleaned data to new CSV file
df.to_csv('customer_shopping_cleaned.csv', index=False)

print("✅ Cleaned data saved successfully as customer_shopping_cleaned.csv")