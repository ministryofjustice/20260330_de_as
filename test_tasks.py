"""
-----------------------------------
MOJ Data Engineering Technical Test
-----------------------------------

In this test you will need to ingest and process data from two different sources.
This data needs to be filtered, combined, enriched and then output into a CSV file for stakeholders.

- You will be scored separately for each task. It is better to attempt all tasks at least partially
  rather than spending lots of time achieving a perfect solution for one task.
- You are free to approach the tasks and structure your code as you see fit.
- You do not have to write your code in this file.
- You should consider that this code will be maintained and used by other engineers,
  stored on GitHub and deployed into a production environment in the cloud.

The environment already has the following packages installed and available for use:
- pandas
- duckdb
- pytest
- unittest

You can complete the full test with the above packages, plus standard library packages.
However, please feel free to use any additional open source packages you feel are appropriate.

"""

# -------------
# Task 1: Setup
# -------------

# A) Create a new branch from main called 'tech-test-{yourname}'


# --------------------------------
# Task 2: Load and filter CSV data
# ----------- ---------------------

# A CSV file containing severity ratings for offences committed in Leicestershire
# has been provided in 'data/crime_severity.csv'.

# A) Load this CSV file into an appropriate data structure for conducting enrichment and analysis

# Our stakeholders only require data for offences that have:
#       - a category of 'other-crime', 'public-order' or 'violent-crime'
#       - a severity of 2 or higher

# B) Produce a single dataset containing only the required records


# ---------------------------------
# Task 3: Load and filter JSON data
# ---------------------------------

# Additional data for these offences has been collected from an API, and is available in
# JSON format in 'data/police_api_data.json'.
# This data contains all crimes, with 'no location' in Leicestershire, that were recorded in '2024-03'

# A) Load this JSON file into an appropriate data structure for conducting enrichment and analysis

# Our stakeholders only require data for offences that have:
#       - a category of 'other-crime', 'public-order' or 'violent-crime'
#       - have an outcome_status of either 'Unable to prosecute suspect' or 'Court result unavailable'

# B) Produce a single dataset containing only the required records from the JSON file


# --------------------------------
# Task 4: Join and enrich the data
# --------------------------------

# A new dataset needs to be created from the CSV and JSON files, containing only these fields:
#       - id
#       - category
#       - severity
#       - outcome_status_category
#       - month

# A) Join the CSV and JSON data together into a dataset containing only the required fields, where
#    each offence consists of a single record (holding the combined CSV and JSON data)

# B) If not already handled in part A, remove any duplicate columns arising from the join

# C) Add an additional field to the dataset which categorises a severity of 2 as 'low',
#    severity of 3 as 'medium' and severity of 4 as 'high'

# D) Output the data set as a CSV to 'output/combined_crime_data.csv'


# --------------------
# Task 5: SQL Querying
# --------------------

# Our stakeholders have requested some quick analysis of the data to help them shape
# a new policy. They would like to know how many 'public-order' offences there have been
# of each severity. They need to complete the below table:

# | Category      | Severity | Count |
# |---------------|----------|-------|
# | public-order  | low      |       |
# | public-order  | medium   |       |
# | public-order  | high     |       |

# The code to load the data into duckdb and run the SQL query is provided below.

# A) Change the second SQL query, which is currently selecting all the data from 'combined_crime_data',
#    to instead produce the required table


import duckdb


def query_via_duckdb():
    con = duckdb.connect()
    con.execute(
        "CREATE TABLE combined_crime_data AS SELECT * FROM read_csv_auto('output/combined_crime_data.csv');"
    )
    result = con.execute(
        """
        SELECT * from combined_crime_data
        """
    ).fetchdf()

    print(result)


# ---------------
# Task 6: Testing
# ---------------

# A colleague has produced a function to identify cases which were added to the
# system late, and which are stil open for investigation.
# Some sample input data is provided to illustrate how the function should work

# A) Write appropriate unit tests for the function

from datetime import date


def find_open_late_offences(
    late_crime_data: list[dict[str, str]],
    cutoff_date: date,
) -> list[dict[str, str]]:
    """Find offences that are still open and were received after a cutoff date.

    Args:
        late_crime_data (list[dict[str, str]]): A list of dictionaries representing late crime data.
        cutoff_date (date): A date representing the cutoff date.

    Returns:
        A list of dictionaries representing open late offences.

    Raises:
        ValueError: If the cutoff date is in the future.
    """

    if cutoff_date > date.today():
        raise ValueError("Cutoff date cannot be in the future.")

    open_late_offences: list[dict[str, str]] = []
    for offence in late_crime_data:
        if (
            offence["outcome"] == "Under investigation"
            and date.fromisoformat(offence["date"]) > cutoff_date
        ):
            open_late_offences.append(offence)
    return open_late_offences


late_offence_data = [
    {
        "category": "public-order",
        "date": "2024-05-01",
        "outcome": "Closed",
    },
    {
        "category": "public-order",
        "date": "2024-05-02",
        "outcome": "Under investigation",
    },
]
print(find_open_late_offences(late_offence_data, date(2024, 5, 1)))


# -------------
# Task 7: Close
# -------------

# A) Commit your code to the branch 'tech-test-{yourname}'
# B) Push the branch to GitHub
