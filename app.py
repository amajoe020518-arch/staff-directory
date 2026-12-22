import sqlite3
from flask import Flask, request

app = Flask(__name__)
DB = "staff.db"

def find_staff(name):
  conn = sqlite3.connect(DB)
  rows = conn.execute(f"SELECT name, team FROM staff WHERE name = '{name}'").fetchall()
  conn.close()
  return rows

@app.route("/staff")
def staff():
  return {"results": find_staff(request.args.get("name", ""))}

if __name__ == "__main__":
  app.run(debug=True)
