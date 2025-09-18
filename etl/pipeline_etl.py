from prefect import flow

from etl.extract import extract_data
from etl.load import load_data
from etl.transform import transform_data

@flow
def pipeline_etl(path_files_csv, path_files_parquet):
    dataframes = extract_data(path_files=path_files_csv)
    transformed = transform_data(dataframes=dataframes)
    load_data(transformed=transformed, path_files_parquet=path_files_parquet)
    print("Pipeline Completed")


if __name__ == '__main__':
    path_files_csv = '../data/raw'
    path_files_parquet = '../data/processed'
    pipeline_etl(path_files_csv=path_files_csv, path_files_parquet=path_files_parquet)
