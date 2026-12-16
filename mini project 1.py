#1) installing the required libraries & collecting the data & refining
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_excel(r"D:\\DEPI Course\\Technical\\Mini project 1\\Sample - Superstore.xls")
# Object-Oriented Programming (OOP) & Exception Handling
# ========================================================
class SuperstoreAnalyzer:
    def __init__(self, filepath):
        self.filepath = filepath
        self.df = None
    def load_data(self):
        try:
            self.df = pd.read_excel(self.filepath)
            print("Data loaded successfully via SuperstoreAnalyzer class!")
            return self.df
        except Exception as e:
            print(f" Error loading file: {e}")
            return None
#inspecting metadata and data set structure
#========================================================
# Making a ready function to read sheets and return all of its data to be explored
def dat_exploring (file_input):
    if isinstance(file_input,str):
        df= pd.read_excel(file_input)
    elif isinstance (file_input, pd.DataFrame):
        df = file_input
    else:
        raise TypeError('please input file path as string or Pandas DataFrame')
    print("_______Data information:_______")
    df.info()
    print("_____Data description(max, min, mean, etc.):_______")
    print(df.describe()) # to show max, min, mean, etc.
    print("_______First 5 rows:_______")
    print(df.head())
    print('_______Nulls:_______')
    print(df.isnull().sum())
    print('_______Dataset shape:_______')
    print(df.shape)
    return df
#========================================================
#data cleaning for duplicates and missing values, data formatting
df['Order Date'] = pd.to_datetime(df['Order Date'], format= '%y-%m-%d')
df['Ship Date'] = pd.to_datetime(df['Ship Date'], format='%y-%m-%d')
df['Sales'] = df['Sales'].replace({r'\$': '', ',': ''}, regex=True)
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
df.drop_duplicates(inplace=True)
df.dropna(axis=0, inplace=True)
# also we can make the process above as a function to import it in the future:
def data_cleaning(dataframe):
    df= dataframe.copy() # to make a copy from the df and edit it (avoid danger)
    unnecessary_cols = ['Row ID', 'Country', 'Postal Code','Customer ID','Customer Name','City', 'State', 'Postal Code', 'Product ID', 'Order ID', 'Product Name']
    cols_to_drop = [col for col in unnecessary_cols if col in df.columns]
    df.drop(columns=cols_to_drop, inplace=True)
    if 'Order Date' in df.columns: # if i found the mentioned column in df then do the action
        df['Order Date'] = pd.to_datetime(df['Order Date'], format= '%y-%m-%d', errors= 'coerce')
    if 'Ship Date' in df.columns: # if i found the mentioned column in df then do the action
        df['Ship Date'] = pd.to_datetime(df['Ship Date'], format='%y-%m-%d', errors='coerce')
    if 'Sales' in df.columns: # if i found the mentioned column in df then do the action
        df['Sales'] = df['Sales'].replace({r'\$': '', ',': ''}, regex=True)
        df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
    df = df.drop_duplicates()
    df = df.dropna(axis=0)
    return df

df = data_cleaning(df)
#aslo we can import this function from another python file (file must be in the same folder) (imported in line 6 )
from functions import data_cleansing 
data_cleansing(df)
print("_______Nulls after cleaning_______")
print(df.isnull().sum())
# Outliers
print('_______Outliers_______')
def outliers_detector (df, column_name = 'Sales'):
    Q1 = df[column_name].quantile(0.25)
    Q3 = df[column_name].quantile(0.75)
    IQR = Q3 - Q1
    maxivalue = Q3+1.5* IQR
    minivalue = Q1-1.5*IQR
    upperout = df[column_name] > maxivalue
    lowerout = df[column_name] < minivalue
    print(f"Upper Outliers ({column_name}): {upperout.sum()}")
    print(f"Lower Outliers ({column_name}): {lowerout.sum()}")
    return df[~(upperout | lowerout)]
df_clean_profit = outliers_detector(df, column_name='Profit')
df_clean_sales = outliers_detector(df, column_name="Sales")
#========================================================
# Creating columns such as Profit Margin, Shipping Duration, and Sales Performance Category.
print('_______ Profit Margin_______')
df['Profit_Margin'] = df['Profit'] / df['Sales'] * 100
print(df['Profit_Margin'])
print('_______Shipping Duration in days_______')
df['Shipping_Duration'] = (df['Ship Date'] - df['Order Date']).dt.days #.dt.days used to make it into int. only to use it in math
print(df['Shipping_Duration'])
from functions import preformance_categories
df['Sales Performance Category'] = df['Sales'].apply(preformance_categories) #to apply the mentioned column on the function #output 0
print(df['Sales Performance Category']) 
print(df['Sales Performance Category'].isnull().sum()) #to assure that all of sales are categorized
#========================================================
#Build modular Python functions for scalable analytical workflows
#already made in functions.py and used above for cleaning and applying new column
#========================================================
#Perform advanced exploratory data analysis (EDA).
print('_______Region total of Sales & Profit_______')
region_df = df.groupby('Region')[['Sales', 'Profit']].sum().sort_values(by='Sales', ascending=False)
print(region_df)
region_df.plot(kind='bar', figsize=(9, 5))
plt.title('Sales & Profit by Region')
plt.ylabel('Amount ($)')
plt.xticks(rotation=0)
plt.tight_layout() #to generate a chart without scrolling
plt.show()
print('_______Total of Sales & Profit for Categories_______') #also we can use it on sub-categories to have more info
categorized_df = df.groupby('Category')[['Sales', 'Profit']].sum().sort_values(by='Sales', ascending=False)
print(categorized_df)
categorized_df.plot(kind='bar', figsize=(9,5))
plt.title('Sales & Profit by Category')
plt.ylabel('Amount ($)')
plt.xticks(rotation = 0)
plt.tight_layout()
plt.show()
print('_______ AVG of Categories Sales & Profit_______')
categorized_avg_df = df.groupby('Category')[['Sales', 'Profit']].mean().sort_values(by='Sales', ascending=True)
print(categorized_avg_df)
categorized_avg_df.plot(kind='barh', figsize=(9,5))
plt.title('Category Sales averages')
plt.ylabel('Category')
plt.xlabel('Amount ($)')
plt.tight_layout()
plt.show()
print('_______ AVG of Region Sales & Profit_______')
region_avg_df = df.groupby('Region')[['Sales', 'Profit']].mean().sort_values(by='Sales', ascending=True)
print(region_avg_df)
region_avg_df.plot(kind='barh', figsize=(9,5))
plt.title('Regions Sales averages')
plt.ylabel('Region')
plt.xlabel('Amount ($)')
plt.tight_layout()
plt.show()
print('_______Average Profit Margin or Loss by Regions_______')
region_profit_margin_df = df.groupby('Region')[['Profit_Margin']].mean().sort_values(by='Profit_Margin', ascending=True)
print(region_profit_margin_df)
region_profit_margin_df.plot(kind='bar')
plt.title('Profit Margin or Loss by Regions')
plt.ylabel('Profit Margin (%)')
plt.xlabel('Region')
plt.tight_layout()
plt.show()
print('_______Average Profit Margin by Category_______')
categorized_profit_margin_df = df.groupby('Category')[['Profit_Margin']].mean().sort_values(by='Profit_Margin', ascending= True)
print(categorized_profit_margin_df)
categorized_profit_margin_df.plot(kind='bar')
plt.title("Profit Margin by Category")
plt.ylabel('Profit Margin (%)')
plt.xlabel('Category')
plt.tight_layout()
plt.show()
print('_______Average Shipping Duration by Region_______')
region_duration_avg = df.groupby("Region")[['Shipping_Duration']].mean().sort_values(by= 'Shipping_Duration', ascending= True)
print(region_duration_avg)
region_duration_avg.plot(kind='bar')
plt.title("Average Shipping Duration by Region")
plt.ylabel('Shipping Duration by Day')
plt.xlabel('Region')
plt.tight_layout()
plt.show()
print('_______Average Shipping Duration by Shipping Mode_______')
modes_duration_avg = df.groupby('Ship Mode')[['Shipping_Duration']].mean().sort_values(by= 'Shipping_Duration', ascending= True)
print(modes_duration_avg)
modes_duration_avg.plot(kind='bar')
plt.title("Average Shipping Duration by Mode")
plt.ylabel('Shipping Duration by Day')
plt.xlabel('Ship Mode')
plt.tight_layout()
plt.show()
#========================================================
# Monthly Sales & Profit Trend (best sales is on october)
df['Year_Month'] = df['Order Date'].dt.to_period('M') #i used it to obtain month from the date
Monthly_Sales = df.groupby('Year_Month')[['Sales','Profit']].sum().reset_index()
Monthly_Sales.plot(figsize=(9, 5), marker='o')
plt.title('Monthly Sales & Profit Trend')
plt.ylabel('Amount ($)')
plt.grid(True)
plt.tight_layout()
plt.show()
#========================================================
#colleration between discounts and profit
plt.figure(figsize=(9, 5))
sns.scatterplot(data=df, x='Discount', y='Profit', hue='Category', alpha=0.7)
plt.title('Impact of Discount on Profit')
plt.axhline(0, color='red', linestyle='--')  # zero line to split discounts from profits
plt.tight_layout()
plt.show()
print('_______Correlation Analysis_______')
numeric_cols = df.select_dtypes(include=[np.number])
corr_matrix = numeric_cols.corr()
print(corr_matrix)

plt.figure(figsize=(9, 5))
sns.heatmap(corr_matrix, annot=True, cmap='Blues', fmt='.2f', linewidths=0.5)
plt.title('Correlation Matrix of Numerical Features')
plt.tight_layout()
plt.show()


#========================================================
#Export cleaned CSV
df.to_csv("superstore_cleaned.csv", index=False)
print("Dataset saved successfully as 'superstore_cleaned.csv'")