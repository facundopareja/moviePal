import pandas as pd



def parse_dataset_to_json():
    df = pd.read_csv("movies.csv")
    df = df.fillna(value={
        "genres": "Unknown",
        "keywords": "Unknown",
        "original_language": "Unknown",
        "original_title": "Unknown",
        "overview": "Unknown"
    })
    df = df.dropna()
    return df.to_dict(orient="records")