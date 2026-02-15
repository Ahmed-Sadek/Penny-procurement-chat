
import csv
import os
import sys

# Add the backend directory to the sys.path so we can import from app
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.db import get_database

def load_data():
    db = get_database()
    collection = db.purchase_orders
    
    csv_file_path = os.path.join(os.path.dirname(__file__), 'data', 'PURCHASE ORDER DATA EXTRACT 2012-2015_0.csv')
    
    if not os.path.exists(csv_file_path):
        print(f"Error: File not found at {csv_file_path}")
        return

    print(f"Reading data from {csv_file_path}...")
    
    documents = []
    try:
        with open(csv_file_path, mode='r', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
                # Basic data cleaning: strip whitespace from keys and values
                clean_row = {k.strip(): v.strip() for k, v in row.items() if k}
                documents.append(clean_row)
    except Exception as e:
        print(f"Error reading CSV file: {e}")
        return

    if documents:
        print(f"Found {len(documents)} records. Inserting into MongoDB...")
        try:
            # Clear existing data to avoid duplicates during development/testing
            collection.delete_many({})
            result = collection.insert_many(documents)
            print(f"Successfully inserted {len(result.inserted_ids)} records.")
        except Exception as e:
            print(f"Error inserting data into MongoDB: {e}")
    else:
        print("No data found in CSV file.")

if __name__ == "__main__":
    load_data()
