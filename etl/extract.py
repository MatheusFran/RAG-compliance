import pandas as pd
from prefect import task
import os

@task
def extract_data(path_files):
    dataframes = []

    for file in os.listdir(path_files):
        if file.endswith(".csv"):
            df_file = pd.read_csv(os.path.join(path_files, file))
            dataframes.append(df_file)

    return dataframes