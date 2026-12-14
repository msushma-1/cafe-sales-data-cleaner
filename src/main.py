import csv
from pathlib import Path

def load_data(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader) # here list(reader) ccollects all 10,000 rows into a single list to rows 
    return rows

file_path = Path("data")/"raw"/"dirty_cafe_sales.csv"
rows = load_data(file_path)
# Printing number of rows
print(len(rows)) # 10000
# Printing number of columns and column names using rows[0].keys()
print(len(rows[0])) # 8
print(rows[0].keys())
'''
for row in rows[:5]:
    print(rows)

print(type(rows[0]["Quantity"])) 
'''

def count_missing(rows,column):
    counter = 0
    for row in rows:
        value = row.get(column,"").strip()
        if value == "":
            counter +=1
    return counter       

columns = ['Transaction ID', 'Item', 'Quantity', 'Price Per Unit',
           'Total Spent', 'Payment Method', 'Location', 'Transaction Date']
for column in columns:
    print(column, count_missing(rows, column))


# Output: 
"""
Transaction ID 0
Item 333
Quantity 138
Price Per Unit 179
Total Spent 173
Payment Method 2579
Location 3265
Transaction Date 159
"""

def profile_missing(rows):
    missing_counts = {}
    columns = rows[0].keys()
    for column in columns:
        count = count_missing(rows, column)
        missing_counts[column] = count
    return missing_counts
missing_counts = profile_missing(rows)
print(missing_counts)

# Output: missing_count - {'Transaction ID': 0, 'Item': 333, 'Quantity': 138, 'Price Per Unit': 179, 'Total Spent': 173, 'Payment Method': 2579, 'Location': 3265, 'Transaction Date': 159}


# Calculate the percentage of missing values

def profile_missing_percentage(rows, missing_counts):
    total_rows = len(rows)
    missing_percentages = {}
    for column, count in missing_counts.items(): # .items() - to receive both keys and values 
        print(column,count)
        percentage = round((count/total_rows) * 100, 2)
        missing_percentages[column] = percentage
    return missing_percentages
result = profile_missing_percentage(rows, missing_counts)
print(result)




#{Transation ID: }
