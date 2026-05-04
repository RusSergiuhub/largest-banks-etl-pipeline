# World's Largest Banks ETL Pipeline

## Description

This project is a Python ETL pipeline that extracts data about the world's largest banks by market capitalization, transforms the data using exchange rates, and loads the processed results into both a CSV file and an SQLite database.

The project was developed as part of a data engineering learning module and focuses on the full ETL process: extraction, transformation, loading, and logging.

## Technologies Used

- Python
- Pandas
- BeautifulSoup
- Requests
- SQLite
- CSV
- Web scraping
- ETL pipelines

## Features

- Extracts bank market capitalization data from a web page
- Transforms USD values into GBP, EUR, and INR using exchange rates
- Stores processed data in CSV format
- Loads structured data into an SQLite database
- Logs each stage of the ETL process

## Project Structure

```text
largest-banks-etl-pipeline
├── main.py
├── exchange_rate.csv
├── Largest_banks_data.csv
├── Banks.db
└── code_log.txt
