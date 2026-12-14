import csv
from pathlib import Path

def load_data(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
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

def profile_missing(rows):
    missing_counts = {}
    columns = rows[0].keys()
    for column in columns:
        count = count_missing(rows, column)
        missing_counts[column] = count
    return missing_counts
missing_counts = profile_missing(rows)
print(missing_counts)


