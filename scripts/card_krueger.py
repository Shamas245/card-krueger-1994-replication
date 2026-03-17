import pandas as pd
import numpy as np
import statsmodels.formula.api as smf

# Load fixed width data using codebook column locations
colspecs = [
    (0, 3),    # SHEET
    (4, 5),    # CHAIN
    (6, 7),    # CO_OWNED
    (8, 9),    # STATE
    (25, 30),  # EMPFT
    (31, 36),  # EMPPT
    (43, 48),  # WAGE_ST
    (121, 126), # EMPFT2
    (127, 132), # EMPPT2
    (139, 144),  # WAGE_ST2
    (109, 110)  # STATUS2
]

colnames = [
    'SHEET', 'CHAIN', 'CO_OWNED', 'STATE',
    'EMPFT', 'EMPPT', 'WAGE_ST',
    'EMPFT2', 'EMPPT2', 'WAGE_ST2','STATUS2'
]

df = pd.read_fwf(
    'data/public.dat',
    colspecs=colspecs,
    names=colnames
)
# Convert columns to numeric
# errors='coerce' means: if a value cannot be converted 
# to a number, replace it with NaN (missing value)

numeric_cols = ['EMPFT', 'EMPPT', 'EMPFT2', 'EMPPT2', 
                'WAGE_ST', 'WAGE_ST2']

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

print("Data types after conversion:")
print(df[numeric_cols].dtypes)
print("Shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())
print("\nState distribution:")
print(df['STATE'].value_counts())

# Construct FTE employment for both waves
df['FTE1'] = df['EMPFT'] + (0.5 * df['EMPPT'])
df['FTE2'] = df['EMPFT2'] + (0.5 * df['EMPPT2'])

print("\nFTE wave 1 summary:")
print(df['FTE1'].describe())
print("\nFTE wave 2 summary:")
print(df['FTE2'].describe())
# Keep only restaurants that completed second interview
# STATUS2 = 1 means answered second interview
df['STATUS2'] = pd.to_numeric(df['STATUS2'], errors='coerce')
df_clean = df[df['STATUS2'] == 1]
print(f"\nClean sample size: {len(df_clean)}")
# Compare means by state - this is your Table 3 equivalent
means = df.groupby('STATE')[['FTE1','FTE2']].mean()
print("\nMean FTE by state:")
print(means)
print(df_clean.shape)
print(df_clean.head())
# Reshape from wide to long format
df_long = pd.melt(
    df_clean,
    id_vars=['SHEET', 'STATE'],
    value_vars=['FTE1', 'FTE2'],
    var_name='wave',
    value_name='FTE'
)

print(df_long.shape)
print(df_long.head(8))
# Create after dummy
df_long['after'] = (df_long['wave'] == 'FTE2').astype(int)

# Create interaction term
df_long['NJ_after'] = df_long['STATE'] * df_long['after']

# Drop missing FTE
df_long = df_long.dropna(subset=['FTE'])

print(df_long.shape)
print(df_long[['SHEET','STATE','wave','after','NJ_after','FTE']].head(10))
# Run DiD regression with clustered standard errors
model = smf.ols(
    'FTE ~ STATE + after + NJ_after',
    data=df_long
).fit(cov_type='cluster',
      cov_kwds={'groups': df_long['SHEET']})

print(model.summary())

import os

# Save results table
os.makedirs('output', exist_ok=True)

results = pd.DataFrame({
    'Variable': ['Intercept', 'STATE', 'after', 'NJ_after'],
    'Coefficient': model.params.values,
    'Std_Error': model.bse.values,
    'P_Value': model.pvalues.values
})

results.to_csv('output/results_table.csv', index=False)
print("\nResults saved to output/results_table.csv")