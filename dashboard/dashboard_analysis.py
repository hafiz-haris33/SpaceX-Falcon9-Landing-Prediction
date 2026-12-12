
import pandas as pd

df = pd.read_csv("spacex_launch_dash.csv")


# Launch site analysis
site_summary = df.groupby(
    'Launch Site'
)['class'].agg(
    ['count', 'sum', 'mean']
)

site_summary.columns = [
    'Total Launches',
    'Successful Launches',
    'Success Rate'
]

site_summary['Success Rate'] = (
    site_summary['Success Rate'] * 100
).round(2)

print("\nLAUNCH SITE ANALYSIS\n")
print(site_summary.to_string())


# Payload range analysis
bins = list(range(0, 10001, 1000))

df['Payload Range'] = pd.cut(
    df['Payload Mass (kg)'],
    bins=bins,
    include_lowest=True
)

payload_summary = df.groupby(
    'Payload Range',
    observed=True
)['class'].agg(
    ['count', 'sum', 'mean']
)

payload_summary.columns = [
    'Total Launches',
    'Successful Launches',
    'Success Rate'
]

payload_summary['Success Rate'] = (
    payload_summary['Success Rate'] * 100
).round(2)

print("\nPAYLOAD RANGE ANALYSIS\n")
print(payload_summary.to_string())


# Booster version analysis
booster_summary = df.groupby(
    'Booster Version Category'
)['class'].agg(
    ['count', 'sum', 'mean']
)

booster_summary.columns = [
    'Total Launches',
    'Successful Launches',
    'Success Rate'
]

booster_summary['Success Rate'] = (
    booster_summary['Success Rate'] * 100
).round(2)

print("\nBOOSTER VERSION ANALYSIS\n")
print(booster_summary.to_string())


# Save analysis results
site_summary.to_csv("site_analysis.csv")

payload_summary.to_csv("payload_analysis.csv")

booster_summary.to_csv("booster_analysis.csv")
