import pandas as pd
from prefect import task


@task
def load_data(transformed, path_files_parquet):
    for i, df in enumerate(transformed):
        path = f"{path_files_parquet}/dados_{i}.parquet"
        df.to_parquet(path, engine="pyarrow", index=False)
