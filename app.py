from flask import Flask, render_template, jsonify, send_from_directory
import sqlite3
import os

app = Flask(__name__, template_folder='.')
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE_DIR, "db/energy.db")

def get_db_connection():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    conn = get_db_connection()
    appliances = conn.execute("SELECT * FROM appliance_master").fetchall()
    conn.close()
    return render_template("index.html", appliances=appliances)

@app.route("/get_ratings/<int:appliance_id>")
def get_ratings(appliance_id):
    conn = get_db_connection()
    ratings = conn.execute("SELECT rating, energy_consumption FROM appliance_rating WHERE appliance_id = ?", (appliance_id,)).fetchall()
    conn.close()
    return jsonify([dict(r) for r in ratings])

@app.route("/get_rate/<category>")
def get_rate(category):
    conn = get_db_connection()
    row = conn.execute("SELECT rate_per_unit FROM energy_charges WHERE category = ?", (category,)).fetchone()
    conn.close()
    return jsonify({"rate_per_unit": row["rate_per_unit"] if row else 0})

@app.route("/bargraph")
def bargraph():
    conn = get_db_connection()
    appliances = conn.execute("SELECT * FROM appliance_master").fetchall()
    conn.close()
    return render_template("bargraph.html", appliances=appliances)

if __name__ == "__main__":
    app.run(debug=True)