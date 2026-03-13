import mysql.connector
import pandas as pd

db = mysql.connector.connect(
host="localhost",
user='user',
password='1234',
database='uztelecomdb'
)

query = "SELECT * FROM clients"
df = pd.read_sql(query, db)

df.to_excel("clients.xlsx", index=False)
db.close()
print("<<<HOOOLLEEE SH*TTTT>>>\n"
      "" * 200)
