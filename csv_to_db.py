import csv
import sqlite3

def create_table(cursor, table_name, columns):
    columns_str = ', '.join([f'[{col}] TEXT' for col in columns])
    cursor.execute(f"CREATE TABLE IF NOT EXISTS {table_name} ({columns_str})")

def insert_data(cursor, table_name, columns, data):
    placeholders = ', '.join(['?' for _ in range(len(columns))])
    columns_escaped = ', '.join([f'[{col}]' for col in columns])
    cursor.executemany(f"INSERT INTO {table_name} ({columns_escaped}) VALUES ({placeholders})", data)

def csv_to_sqlite(csv_file, db_file, table_name, columns):
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()

    create_table(cursor, table_name, columns)

    with open(csv_file, 'r', newline='', encoding='utf-8') as csvfile:
        csvreader = csv.reader(csvfile)
        next(csvreader)  # Başlık satırını atla
        data = [row for row in csvreader]

    insert_data(cursor, table_name, columns, data)

    conn.commit()
    conn.close()

# Kullanım
csv_file = 'eu-ets.csv'
db_file = 'eu-ets.db'
table_name = 'data'
columns = ['country_code','country','main activity sector name','ETS information','year','value','unit']

csv_to_sqlite(csv_file, db_file, table_name, columns)
