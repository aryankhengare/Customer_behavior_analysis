import pandas as pd
from sqlalchemy import create_engine

df=pd.read_csv(r"C:\Users\Aryan\OneDrive\Desktop\customer shopping behaviour analysis\python cleaning\customer_shopping_behavior.csv")

# Understanding the data
print(df.head())
print(df.info())
print(df.describe(include="all"))
print(df.shape)

#Fixing null  values
print(df.isnull().sum())#only review rating column contains 37 null values
df["Review Rating"]=df.groupby("Category")["Review Rating"].transform(lambda x:x.fillna(x.median()))
# # Why use median instead of mean?
# - Median: Less affected by unusually high or low ratings.
# - Mean: Can be affected by extreme values.

#Converting all colums names into snake cases so it cannot produce type eror
df.columns=df.columns.str.lower()
df.columns=df.columns.str.replace(" ","_")
print(df.columns)

# changing name of purchase amount column
df=df.rename(columns={"purchase_amount_(usd)":"purchase_amount"})

# adding age group column
labels=['Young Adult',"Adult","Middle Age","Senior"]
df["age_group"]=pd.cut(
    df["age"],
    bins=[17,30,45,60,120],
    labels=labels
)
print(df[["age","age_group"]])

# creting numeric column for purchase_frequency_days to perform better numeric operations
frequency_mapping={
    'Fortnightly':14,
    'Weekly':7,
    'Annually':365,
  'Quarterly':90,
 'Bi-Weekly':14,
   'Monthly':30,
 'Every 3 Months':90
}
df["purchase_frequency_days"]=df["frequency_of_purchases"].map(frequency_mapping)
print(df[["purchase_frequency_days","frequency_of_purchases"]])

# droping promo_code column and keeping discount applied column because both are showing same results
print(df["discount_applied"]==df["promo_code_used"]).all()
df=df.drop("promo_code_used",axis=1)
print(df.columns)

# Downloading cleaned file to perform operations
df.to_csv("Cleaned_file.csv",index=False)
print("data")


# # connecting the database
username = "root"
password = "aryan%40%40%4012"
host = "localhost"
port = "3306"
database ="customer_behaviour"
engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}"
)
try:
    with engine.connect() as conn:
        print("MySQL Connected Successfully!")
except Exception as e:
    print("Connection Failed:", e)

# # now loading the data into my sql
df.to_sql(
    name="customers",
    con=engine,
    if_exists="replace",
    index=False
)
print("Data sucessfully loaded into my sql")

