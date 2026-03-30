import duckdb
import json
import os
import pandas as pd

crime_severity = pd.read_csv('data/crime_severity.csv')
print(crime_severity.head())

def filter_crime_dataset(df: pd.DataFrame):

    category_mask = (df['category'] == 'other-crime') | (df['category'] == 'public-order') | (df['category'] == 'violent-crime')

    severity_mask = df['severity'] >= 2

    return df[category_mask & severity_mask]

def filter_police_dataset(df: pd.DataFrame):

    category_mask = (df['category'] == 'other-crime') | (df['category'] == 'public-order') | (df['category'] == 'violent-crime')

    outcome_status_mask = df['outcome_status_category'].isin(['Unable to prosecute suspect', 'Court result unavailable'])

    return df[category_mask & outcome_status_mask]

crime_severity_filtered_df = filter_crime_dataset(crime_severity)

os.makedirs('output', exist_ok=True)

crime_severity_filtered_df.to_csv('output/filtered_cases.csv', index=False)

police_data_records = []

with open('data/police_api_data.json') as f:
    police_api_data = json.load(f)

for record in police_api_data:

    entry = {
        'category': record.get('category'),
        'location_type': record.get('location_type'),
        'location': record.get('location'),
        'context': record.get('context'),
        'outcome_status_category': record.get('outcome_status').get('category'),
        'outcome_status_date': record.get('outcome_status').get('date'),
        'persistent_id': record.get('persistent_id'),
        'id': record.get('id'),
        'location_subtype': record.get('location_subtype'),
        'month': record.get('month')
    }

    police_data_records.append(entry)

police_data_df = pd.DataFrame(police_data_records)

#print(police_data_df.head())

filtered_police_data_df = filter_police_dataset(police_data_df)

filtered_police_data_df.to_csv('output/filtered_police_data.csv', index=False)

print(crime_severity_filtered_df.columns)
print(filtered_police_data_df.columns)

merged_df = crime_severity_filtered_df.merge(filtered_police_data_df, on='id', how='outer')

merged_df = merged_df[['id', 'category_x', 'severity', 'outcome_status_category', 'month']].rename(columns={ 'category_x': 'category' })

def assign_category(val):
    if val == 2:
        return 'low'

    if val == 3:
        return 'medium'

    if val == 4:
        return 'high'

merged_df['severity_category'] = merged_df['severity'].apply(assign_category)

merged_df.to_csv('output/combined_crime_data.csv', index=False)

print(merged_df.head())
print(merged_df.columns)

def query_via_duckdb():
    con = duckdb.connect()
    con.execute(
        "CREATE TABLE combined_crime_data AS SELECT * FROM read_csv_auto('output/combined_crime_data.csv');"
    )
    result = con.execute(
        """
        SELECT category Category, severity_category Severity, count(*) Count
        from combined_crime_data
        where category = 'public-order'
        group by category, severity_category
        """
    ).fetchdf()

    print(result)

query_via_duckdb()