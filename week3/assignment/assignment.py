import sqlite3
import pandas as pd

connection = sqlite3.connect('./lab4data/lab.db')

result = pd.read_sql_query("SELECT * FROM sales;", connection)
print(result.head(5))
