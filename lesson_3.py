import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt
from io import BytesIO
import base64

start_date = '2024-01-01'
end_date = '2024-12-31'

date_range = pd.date_range(start=start_date, end=end_date)

reg_users_data = {
    datetime.strptime("2024-03-01", '%Y-%m-%d').date(): 54,
    datetime.strptime("2024-03-12", '%Y-%m-%d').date(): 18,
    datetime.strptime("2024-04-08", '%Y-%m-%d').date(): 70,
    datetime.strptime("2024-05-14", '%Y-%m-%d').date(): 101,
    datetime.strptime("2024-05-21", '%Y-%m-%d').date(): 47,
    datetime.strptime("2024-08-01", '%Y-%m-%d').date(): 90,
    datetime.strptime("2024-08-15", '%Y-%m-%d').date(): 69,
    datetime.strptime("2024-11-21", '%Y-%m-%d').date(): 168,
}
deposit_sum_data = {
    datetime.strptime("2024-03-01", '%Y-%m-%d').date(): 300,
    datetime.strptime("2024-04-01", '%Y-%m-%d').date(): 555,
    datetime.strptime("2024-05-01", '%Y-%m-%d').date(): 437,
    datetime.strptime("2024-05-26", '%Y-%m-%d').date(): 801,
    datetime.strptime("2024-06-01", '%Y-%m-%d').date(): 520,
    datetime.strptime("2024-06-18", '%Y-%m-%d').date(): 200,
    datetime.strptime("2024-10-01", '%Y-%m-%d').date(): 900,
}

data = dict()
for date in date_range:
    data[date.date()] = dict()


def append_new_values(base_dict: dict, values_dict: dict, key_str: str) -> dict:
    for key, value in values_dict.items():
        if key in base_dict.keys():
            if key_str in base_dict.get(key).keys():
                base_dict[key][key_str].append(value)
            else:
                base_dict[key][key_str] = value
        else:
            base_dict[key] = dict()
            base_dict[key][key_str] = value
    for item in base_dict.values():
        if key_str not in item.keys():
            item[key_str] = 0
    return base_dict


data = append_new_values(base_dict=data, values_dict=reg_users_data, key_str="REGISTER USERS COUNT")
data = append_new_values(base_dict=data, values_dict=deposit_sum_data, key_str="FIRST DEPOSIT SUM")

dataframe = pd.DataFrame.from_dict(data=data)

pd.set_option('display.max_columns', None)
dataframe = pd.DataFrame.from_dict(data=data)
dataframe.columns = pd.to_datetime(dataframe.columns)
turned_df = dataframe.T
# Group by month
df_grouped_month = turned_df.groupby(pd.Grouper(freq='ME')).sum()
rollback_df = df_grouped_month.T
rollback_df.columns = rollback_df.columns.strftime('%m-%Y')
print(rollback_df)
plot_df = rollback_df.T
# Create a bar plot
plt.figure(figsize=(10, 6))
plt.plot(rollback_df.columns, rollback_df.loc['REGISTER USERS COUNT'], marker='o', label='REGISTER USERS COUNT')
plt.plot(rollback_df.columns, rollback_df.loc['FIRST DEPOSIT SUM'], marker='o', label='FIRST DEPOSIT SUM')
plt.xlabel('Month')
plt.ylabel('Count / Sum')
plt.title('User Registration and Deposit Trends')
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()

# Convert the plot to a base64-encoded image
buffer = BytesIO()
plt.savefig(buffer, format='png')
buffer.seek(0)
plot_data = base64.b64encode(buffer.getvalue()).decode('utf-8')
plt.close()

# Plotting
plt.figure(figsize=(12, 6))
bar_width = 0.35
index = range(len(rollback_df.columns))
plt.bar(index, rollback_df.loc['REGISTER USERS COUNT'], bar_width, label='REGISTER USERS COUNT')
plt.bar([i + bar_width for i in index], rollback_df.loc['FIRST DEPOSIT SUM'], bar_width, label='FIRST DEPOSIT SUM')
plt.xlabel('Month')
plt.ylabel('Count / Sum')
plt.title('User Registration and Deposit Trends')
plt.xticks([i + bar_width / 2 for i in index], rollback_df.columns)
plt.legend()
plt.tight_layout()
# Convert the plot to a base64-encoded image
buffer = BytesIO()
plt.savefig(buffer, format='png')
buffer.seek(0)
plot_data_3 = base64.b64encode(buffer.getvalue()).decode('utf-8')
plt.close()

# Create a pie chart
register_users_count = rollback_df.loc['REGISTER USERS COUNT']
plt.figure(figsize=(8, 8))
plt.pie(register_users_count, labels=rollback_df.columns, autopct='%1.1f%%')
plt.title('Registration user count')
plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle
buffer = BytesIO()
plt.savefig(buffer, format='png')
buffer.seek(0)
plot_data_1 = base64.b64encode(buffer.getvalue()).decode('utf-8')
plt.close()  # Create a pie chart

register_users_count = rollback_df.loc['FIRST DEPOSIT SUM']
plt.figure(figsize=(8, 8))
plt.pie(register_users_count, labels=rollback_df.columns, autopct='%1.1f%%')
plt.title('First deposit sum')
plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle
buffer = BytesIO()
plt.savefig(buffer, format='png')
buffer.seek(0)
plot_data_2 = base64.b64encode(buffer.getvalue()).decode('utf-8')
plt.close()  # Create a pie chart

table = rollback_df.to_html()
# Generate HTML
html_content = f"""
<html>
<head>
    <title>Sample Plot</title>
</head>
<body>
    <style>
        .container {{
            max-width: 1024px;
            margin: 10px auto;
        }}
        table {{
            width: 100%;
        }}
    </style>
    <div class="container">
        <h1>User Report</h1>
        <div>
            {table}
        </div>
        <div>
            <img src="data:image/png;base64,{plot_data}" alt="Bar Plot" style="width: 100%">
        </div>
        <div>
            <img src="data:image/png;base64,{plot_data_3}" alt="Bar Plot" style="width: 100%">
        </div>
        <div>
            <img src="data:image/png;base64,{plot_data_1}" alt="Bar Plot" style="width: 100%">
        </div>
        <div>
            <img src="data:image/png;base64,{plot_data_2}" alt="Bar Plot" style="width: 100%">
        </div>
    </div>
</body>
</html>
"""

with open('output.html', 'w') as f:
    f.write(html_content)
# Group by year
df_grouped_month = turned_df.groupby(pd.Grouper(freq='YE')).sum()
rollback_df = df_grouped_month.T
rollback_df.columns = rollback_df.columns.strftime('%Y')
print(rollback_df)
