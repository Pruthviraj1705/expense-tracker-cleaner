import pandas as pd

df = pd.read_csv("student_expenses.csv")
print(df.head())
print(df.info())

df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')    # coerce is used for swwappind invalid values and empty spaces by NaN
print(df['Amount'])

df = df.dropna(subset=['Amount'])
print(df.shape)

df['Category'] = df['Category'].str.strip().str.title()
print(df['Category'].unique())

df['Category'] = df['Category'].fillna('Uncategorized')
print(df['Category'].unique())

df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')
print(df['Date'])

df = df.drop_duplicates()
print(df.shape)

summary = df.groupby('Category')['Amount'].sum().sort_values(ascending=False)
print(summary)

df.to_csv('cleaned_expenses.csv', index=False)
summary.to_csv('category_summary.csv')
print("Files saved")

monthly = df.groupby(df['Date'].dt.to_period('M'))['Amount'].sum()
print(monthly)