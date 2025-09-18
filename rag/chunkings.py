import pandas as pd
import os

def chunkings_rag(path_files):
    chunks = []
    chunk_size = 500

    for file in os.listdir(path_files):
        df = pd.read_parquet(os.path.join(path_files, file))
        chunks_df = [df.iloc[i:i + chunk_size] for i in range(0, len(df), chunk_size)]
        chunks.extend(chunks_df)

    chunks_text = [chunk.to_csv(index=False) for chunk in chunks]

    return chunks_text
