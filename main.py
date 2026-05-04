import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime 
import sqlite3

def log_progress(message):
    timestamp_format = '%Y-%h-%d-%H:-%M:-%S'
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)
    with open("code_log.txt","a") as f:
        f.write(timestamp+ ":" + message+'\n')

log_progress("Preliminaries complete. Initiating ETL process")

def extract():
    bank_list = []
    URL = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'
    response = requests.get(URL)
    html_content = response.text
    soup = BeautifulSoup(html_content,'html.parser')
    tables = soup.find_all("table")
    data_rows = tables[0].find_all("tr")

    for i in range(1,len(data_rows)):
        cells = data_rows[i].find_all("td")
        name = cells[1].get_text(strip=True)
        market_cap = cells[2].get_text(strip=True)
        bank_list.append([name,market_cap])
    
    df = pd.DataFrame(data=bank_list , columns=["Name","MC_USD_Billion"])
    log_progress("Data extraction complete. Initiating Transformation process")
    return df

def transform(df):
    csv_file=pd.read_csv(r'D:\CHESTII_DESKTOP\PROIECT_DATA_E\exchange_rate.csv')
    csv_file_df = pd.DataFrame(data=csv_file)
    df["MC_USD_Billion"]=pd.to_numeric(df["MC_USD_Billion"])

    rata_GBP = csv_file_df["Rate"][1]
    rata_EUR = csv_file_df["Rate"][0]
    rata_INR = csv_file_df["Rate"][2]

    df["MC_GBP_Billion"] = df["MC_USD_Billion"] * rata_GBP
    df["MC_GBP_Billion"] = df["MC_GBP_Billion"].round(2)
    df["MC_EUR_Billion"] = df["MC_USD_Billion"] * rata_EUR
    df["MC_EUR_Billion"] = df["MC_EUR_Billion"].round(2)
    df["MC_INR_Billion"] = df["MC_USD_Billion"] * rata_INR
    df["MC_INR_Billion"] = df["MC_INR_Billion"].round(2)
    log_progress("Data transformation complete. Initiating loading process")
    return df

def load_to_csv(df):
    Output_CSV_Path = './Largest_banks_data.csv' 
    df.to_csv(Output_CSV_Path,index = False)
    log_progress("Data saved to a csv file")

def load_to_db(df):
    database_name = "Banks.db"
    table_name = "Largest_banks"
    conex = sqlite3.connect(database_name)
    df.to_sql(table_name,conex,if_exists="replace",index = False)
    conex.close()
    log_progress("Data loaded to Database as table. Running the query")

def run_queries():
    conex = sqlite3.connect("Banks.db")
    query_1 = "SELECT * FROM Largest_banks"

    result_1 = pd.read_sql(query_1, conex)
    print("Full table: ")
    print(result_1)

    query_2 = "SELECT Name, MC_GBP_Billion FROM Largest_banks"

    result_2 = pd.read_sql(query_2, conex)
    print("London office: ")
    print(result_2)

    query_3 = "SELECT Name, MC_EUR_Billion FROM Largest_banks"

    result_3 = pd.read_sql(query_3, conex)
    print("Berlin office:")
    print(result_3)

    query_4 = "SELECT Name, MC_INR_Billion FROM Largest_banks"

    result_4 = pd.read_sql(query_4, conex)
    print("New Delhi office:")
    print(result_4)

    conex.close()
    log_progress("SQL queries executed successfully")
    log_progress("Process Complete")

df = extract()
df = transform(df)
load_to_csv(df)
load_to_db(df)
run_queries()
