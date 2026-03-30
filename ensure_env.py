# Ensure environment has required libraries
import pandas as pd
import pytest
import unittest
import duckdb as db

# Simple pandas test to verify environment works

# Create a simple DataFrame
data = [("Mercury", 1), ("Venus", 2), ("Earth", 3)]
columns = ["Name", "Number"]

df = pd.DataFrame(data, columns=columns)

# Show the DataFrame
print(df)

# Perform a simple operation (count the number of rows)
count = len(df)

# Print the count
print(f"Number of rows in the DataFrame: {count}")

# Simple DuckDB test to verify environment works
con = db.connect()
con.execute("CREATE TABLE planets AS SELECT * FROM df")
result = con.execute("SELECT COUNT(*) FROM planets").fetchone()
print(f"Number of rows in the DuckDB table: {result[0]}")
