from pathlib import Path

import kagglehub
from kagglehub import KaggleDatasetAdapter

file_path = "movies.csv"
if Path(file_path).is_file():
    print("Dataset is already present! No download required.")
else:
    df = kagglehub.dataset_load(
    KaggleDatasetAdapter.PANDAS,
    "figolm10/movie-dataset",
    file_path,
    )
    df = df.drop(labels=["budget","homepage","id","popularity","production_companies",
                         "production_countries","release_date","revenue",
                         "spoken_languages","status","tagline","title","vote_average",
                         "vote_count","cast","crew","director"], axis=1)
    df.to_csv("movies.csv", index=False)
    print("Dataset was succesfully downloaded to drive.")