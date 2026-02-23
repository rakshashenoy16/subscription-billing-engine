import csv
import logging

def load_csv(filepath):
    records = []
    try:
        with open(filepath, newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                records.append(row)
    except Exception as e:
        logging.error(f"Error loading file {filepath}: {e}")
    return records