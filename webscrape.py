import json5
import requests
import pandas as pd
import sqlite3
import streamlit as st
url='https://www.chess.ca/ext/cfc-data.6b1890277a28d3dc6ab017352e88adac33b3fa40213777d473301931871f22c8.js'
response = requests.get(url)
response.raise_for_status()
text = response.text
start = text.find("{")
end = text.rfind("}") + 1
data = json5.loads(text[start:end])
events = data["events"]
df = pd.DataFrame(events)
print(df.head())
df.to_csv("chess_tournaments.csv", index=False)
df = pd.read_csv("chess_tournaments.csv")
conn = sqlite3.connect("chess_tournaments.db")
df.to_sql("tournaments", conn, if_exists="replace", index=False)
conn.close()
