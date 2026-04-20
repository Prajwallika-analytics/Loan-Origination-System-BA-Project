import pandas as pd
import numpy as np

np.random.seed(33)
n = 1000

loan_types  = ['Personal Loan','Mortgage','Auto Loan','Business Loan','Credit Card']
risk_grades = ['A','B','C','D','E']
branches    = ['New York','Chicago','Los Angeles','Houston','Phoenix']
channels    = ['Online Portal','Branch','Mobile App','Partner Referral']
officers    = ['James Carter','Maria Lopez','David Kim','Sarah Chen','Robert Patel']
quarters    = ['Q1-2023','Q2-2023','Q3-2023','Q4-2023',
               'Q1-2024','Q2-2024','Q3-2024','Q4-2024']

df = pd.DataFrame({
    'Date':           pd.date_range('2023-01-01',periods=n,freq='D').to_series().sample(n,random_state=33).values,
    'Quarter':        np.random.choice(quarters,n),
    'Branch':         np.random.choice(branches,n),
    'Loan_Type':      np.random.choice(loan_types,n),
    'Risk_Grade':     np.random.choice(risk_grades,n,p=[0.30,0.30,0.20,0.12,0.08]),
    'Channel':        np.random.choice(channels,n,p=[0.45,0.25,0.20,0.10]),
    'Loan_Officer':   np.random.choice(officers,n),
    'Loan_Amount':    np.random.randint(5000,500000,n),
    'Credit_Score':   np.random.randint(300,850,n),
    'Annual_Income':  np.random.randint(25000,250000,n),
})

def processing_days(row):
    base = {'Online Portal':3,'Mobile App':4,
            'Partner Referral':7,'Branch':15}[row['Channel']]
    if row['Risk_Grade'] in ['D','E']:   base += np.random.randint(3,8)
    elif row['Risk_Grade'] in ['A','B']: base -= np.random.randint(0,2)
    return max(1, base + np.random.randint(-1,3))

def approval_status(row):
    if row['Risk_Grade'] in ['A','B']:
        return np.random.choice(['Approved','Pending'],p=[0.92,0.08])
    elif row['Risk_Grade'] == 'C':
        return np.random.choice(['Approved','Declined','Under Review'],p=[0.65,0.20,0.15])
    else:
        return np.random.choice(['Declined','Under Review','Approved'],p=[0.65,0.25,0.10])

df['Processing_Days']       = df.apply(processing_days,axis=1)
df['Status']                = df.apply(approval_status,axis=1)
df['Loan_Officer_Score']    = np.round(np.random.uniform(3.0,5.0,n),1)
df['Customer_Satisfaction'] = np.round(np.random.uniform(2.5,5.0,n),1)
df['Processing_Cost']       = df['Processing_Days'].apply(
                              lambda x: round(x*np.random.uniform(25,35),2))
df['SLA_Met']               = df['Processing_Days'].apply(
                              lambda x: 'Yes' if x<=5 else 'No')
df['Interest_Rate']         = np.round(np.random.uniform(3.5,24.0,n),2)
df['Monthly_Payment']       = (df['Loan_Amount']*(df['Interest_Rate']/100/12)).round(2)
df['Date']                  = pd.to_datetime(df['Date']).dt.strftime('%Y-%m-%d')
df                          = df.sort_values('Date').reset_index(drop=True)

df.to_csv('LOS_Performance_Dataset.csv',index=False)
print("Dataset created successfully!")