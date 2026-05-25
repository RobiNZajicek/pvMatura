import sqlite3  # importuje modul pro práci s SQLite databází (malá databáze v souboru)

conn = sqlite3.connect('db.db')
cursor = conn.cursor()