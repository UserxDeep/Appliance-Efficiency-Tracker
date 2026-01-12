import os
import sqlite3

os.makedirs("db", exist_ok=True)
conn = sqlite3.connect("db/energy.db")
cursor = conn.cursor()

# Drop tables to ensure a clean slate and avoid duplicates or constraint errors
cursor.execute("DROP TABLE IF EXISTS appliance_rating")
cursor.execute("DROP TABLE IF EXISTS appliance_master")
cursor.execute("DROP TABLE IF EXISTS energy_charges")

# Create tables [cite: 231-245]
cursor.execute('''CREATE TABLE IF NOT EXISTS appliance_master (
    appliance_id INTEGER PRIMARY KEY AUTOINCREMENT,
    appliance_name TEXT NOT NULL,
    energy_consumption REAL NOT NULL)''')

cursor.execute('''CREATE TABLE IF NOT EXISTS appliance_rating (
    rating_id INTEGER PRIMARY KEY AUTOINCREMENT,
    appliance_id INTEGER NOT NULL,
    rating TEXT NOT NULL,
    energy_consumption REAL NOT NULL,
    FOREIGN KEY (appliance_id) REFERENCES appliance_master (appliance_id))''')

cursor.execute('''CREATE TABLE IF NOT EXISTS energy_charges (
    category TEXT PRIMARY KEY,
    rate_per_unit REAL NOT NULL)''')

# Sample data [cite: 250-271]
appliances = [("Fan", 75.0), ("Light", 60.0), ("TV", 100.0), ("Refrigerator", 200.0), 
              ("Air Conditioner", 1500.0), ("Geyser", 2000.0)]
cursor.executemany("INSERT INTO appliance_master (appliance_name, energy_consumption) VALUES (?, ?)", appliances)

# Populate appliance_rating based on appliance_master data
cursor.execute("SELECT appliance_id, energy_consumption FROM appliance_master")
master_data = cursor.fetchall()
ratings_data = []
for app_id, consumption in master_data:
    # Generate ratings: 3-Star (100%), 4-Star (85%), 5-Star (70%)
    ratings_data.append((app_id, "3-Star", consumption))
    ratings_data.append((app_id, "4-Star", consumption * 0.85))
    ratings_data.append((app_id, "5-Star", consumption * 0.70))
cursor.executemany("INSERT INTO appliance_rating (appliance_id, rating, energy_consumption) VALUES (?, ?, ?)", ratings_data)

# Energy charges [cite: 468-473]
cursor.executemany("INSERT INTO energy_charges (category, rate_per_unit) VALUES (?, ?)", 
                   [("3-Star", 6.0), ("4-Star", 5.5), ("5-Star", 5.0)])

# Convert Watts to kWh [cite: 476]
cursor.execute("UPDATE appliance_master SET energy_consumption = energy_consumption / 1000")
cursor.execute("UPDATE appliance_rating SET energy_consumption = energy_consumption / 1000")

conn.commit()
conn.close()
print("Dataset loaded successfully!")