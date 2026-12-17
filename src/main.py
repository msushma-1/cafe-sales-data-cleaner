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

# Find minimum and maximum numerical values

def profile_numeric_ranges(rows): # receives the entire dataset as rows
    numeric_columns = ["Quantity", "Price Per Unit", "Total Spent"] # selecting 3 numerical columns for the task
    value_ranges = {} # Empty dictionary will store final min and max values
    for column in numeric_columns: # one column at a time
        numeric_values = [] # valid numbers from the current column.
        for row in rows:
            value = row.get(column,"").strip() # here column will be Quantity, Price Per unit and Total Spent
            if value in["", "ERROR", "UNKNOWN"]:
                continue
            try:
                number = float(value)
            except ValueError:  # Handle a failed conversion
                continue
            numeric_values.append(number) # adds each successfully converted number to the list.
        if numeric_values:
            min_values = min(numeric_values)
            max_values = max(numeric_values)
        else:
            min_value = None
            max_value = None
        value_ranges[column] = {
            "min": min_values,
            "max": max_values

        }
    return value_ranges
result = profile_numeric_ranges(rows)
print(result)

# Result : {'Quantity': {'min': 1.0, 'max': 5.0}, 'Price Per Unit': {'min': 1.0, 'max': 5.0}, 'Total Spent': {'min': 1.0, 'max': 25.0}}

# Counting ERROR and UNKNOWN values
def profile_invalid_values(row):
    invalid_counts={}
    columns = row[0].keys() # Extract all the column names from first row
    for column in columns:
        error_count = 0
        unknown_count = 0
        for row in rows:
            value = row.get(column, "").strip() #Extracting the current column's value
            if value == "ERROR":
                error_count +=1
            elif value == "UNKNOWN":
                unknown_count += 1
        invalid_counts[column]= {
            "ERROR":error_count,
            "UNKNOWN":unknown_count
        }
    return invalid_counts
result = profile_invalid_values(rows)
print(result)

# {'Transaction ID': {'ERROR': 0, 'UNKNOWN': 0}, 'Item': {'ERROR': 292, 'UNKNOWN': 344}, 'Quantity': {'ERROR': 170, 'UNKNOWN': 171}, 'Price Per Unit': {'ERROR': 190, 'UNKNOWN': 164}, 'Total Spent': {'ERROR': 164, 'UNKNOWN': 165}, 'Payment Method': {'ERROR': 306, 'UNKNOWN': 293}, 'Location': {'ERROR': 358, 'UNKNOWN': 338}, 'Transaction Date': {'ERROR': 142, 'UNKNOWN': 159}}


# Identifying duplicate transactions

def profile_duplicates(rows):
    seen_ids = set() # Store all valid IDs encountered so far
    duplicate_ids = set() # Store IDs that appear more than once
    duplicate_count = 0 # 	Counts repeated transaction IDs after their first occurrence
    invalid_id_count = 0 # Counts empty, ERROR and UNKNOWN transaction IDs
    for row in rows:
        transaction_id = row.get("Transaction ID","").strip()
        # Skip invalid transaction IDs
        if transaction_id.upper() in ["","ERROR","UNKNOWN"]:
            invalid_id_count += 1
            continue
        # Check whether the ID already exists
        if transaction_id in seen_ids:
            duplicate_count += 1
            duplicate_ids.add(transaction_id)
        else:
            seen_ids.add(transaction_id)
    return {
        "duplicate_count": duplicate_count,
        "duplicate_ids": duplicate_ids,
        "invalid_id_count": invalid_id_count
    }
result = profile_duplicates(rows)
print(result)
# {'duplicate_count': 0, 'duplicate_ids': set(), 'invalid_id_count': 0}

