from prefect import task


@task
def transform_data(dataframes):
    transformed_dataframes = []
    for df in dataframes:
        df = df.dropna(how='all')
        df = df.drop_duplicates()
        df = df.applymap(lambda x: x.lower() if isinstance(x, str) else x)
        transformed_dataframes.append(df)

    return transformed_dataframes
