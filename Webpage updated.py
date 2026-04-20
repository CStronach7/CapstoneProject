#Import libraries

from flask import Flask, render_template, abort
from datetime import datetime
import sqlite3

#Create Flask app
app = Flask(__name__)

#Specify allowed posters with -1 being the first social engineering principal investigator and -2 being the second social engineering principal used and -2 being the second.
ALLOWED_POSTERS = {
    "SIWB-1",
    "SIWB-2",
    "IG-1",
    "IG-2",
    "RB-1",
    "RB-2",
    "GSA-1",
    "GSA-2",
}

#Create the scan logs to store the collected data if it doesn't already exist
def init_db():
    with sqlite3.connect("scan_logs.db", timeout=10) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS scan_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                poster_id TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        """)
        conn.commit()

#Set what data is to be stored in the scan log file
def log_scan(poster_id):
    with sqlite3.connect("scan_logs.db", timeout=10) as conn:
        cursor = conn.cursor()
        cursor.execute(
		"INSERT INTO scan_logs (poster_id, timestamp) VALUES (?, ?)",
            	(poster_id, datetime.utcnow().isoformat())
        )
        conn.commit()

init_db()

@app.route("/")
def home():
    return "QR Study Running"

#if not one of the subdirectories specified return 404 not found
@app.route("/<poster_id>")
def track(poster_id):
    if poster_id not in ALLOWED_POSTERS:
        abort(404)

#Set the webpage to return the created html landing page when viewing one of the subdirectories
    log_scan(poster_id)
    return render_template("info.html", poster_id=poster_id)

if __name__ == "__main__":
    app.run(debug=True)