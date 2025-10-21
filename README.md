# Data Engineering (ETL and DW)

The goal of this project is to implement a small data warehouse. To achieve this, we will develop an ETL process using Python that extracts data from existing CSV files and persists it to a PostgreSQL database following dimensional modelling.

Step 1:
Load the six datasets given into your Python environment using Pandas

Step 2:
Clean the individual dataframes and make them dimensional tables, which have unique ID's called Primary keys

Step 3:
Using the concept of Business Logic "Merge Dimension" Tables based on their Primary Keys to form a fact table

Step 4:
Reduce the columns in the fact table by dropping columns that are not necessary for answering the project's questions.

Step 5:
Connect Python environment to the PostgreSQL Database using psycopg2 and sqlalchemy libraries

Step 6:
Load dimensional tables and Facts table to the PostgreSQL Database.

SUMMARY!
This approach ensures a systematic and manageable way to create a dimensional table and a fact table by:
Creating a dimensional table from the given datasets.
Merging data from the dimensional tables to create a fact table.
Loading the dimensional tables and the fact table into PostgreSQL.