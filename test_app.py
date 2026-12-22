import sqlite3

import pytest

import app

@pytest.fixture
def client(tmp_path, monkeypatch):
  db = tmp_path / "staff.db"
  conn = sqlite3.connect(db)
  conn.execute("CREATE TABLE staff (name TEXT, team TEXT)")
  conn.executemany("INSERT INTO staff VALUES (?, ?)", [
    ("Ada Obi", "Payments"), ("Tunde Bello", "Support"),
    ("Ngozi Eze", "Payments"), ("Kemi Ade", "Risk")])
  conn.commit()
  conn.close()
  monkeypatch.setattr(app, "DB", str(db))
  return app.app.test_client()

def test_lookup_finds_staff(client):
  assert client.get("/staff?name=Ada Obi").json["results"] == [["Ada Obi", "Payments"]]
