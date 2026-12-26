from pathlib import Path

import kagglehub
from kagglehub import KaggleDatasetAdapter
import os
import shutil
import logging
from pathlib import Path
from huggingface_hub import hf_hub_download, list_repo_files

os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
logging.getLogger("huggingface_hub").setLevel(logging.ERROR)

ONNX_CANDIDATES = [
    "onnx/model.onnx",
    "onnx/encoder_model.onnx",
    "model.onnx",
]

def download_embedding_model(repo, dest="models"):
    dest = Path(dest) / repo
    dest.mkdir(parents=True, exist_ok=True)
    files = list_repo_files(repo_id=repo)
    onnx_file = next((c for c in ONNX_CANDIDATES if c in files), None)
    if not onnx_file:
        raise FileNotFoundError(f"No ONNX model found in {repo}")

    for remote, local in [
        ("tokenizer.json", "tokenizer.json"),
        (onnx_file, "model.onnx"),
    ]:
        src = hf_hub_download(repo_id=repo, filename=remote)
        dst = dest / local
        if not dst.exists():
            shutil.copy2(src, dst)
            print(f"  saved {dst}")
        else:
            print(f"  exists {dst}")

    onnx_ext = onnx_file + "_data"
    if onnx_ext in files:
        src = hf_hub_download(repo_id=repo, filename=onnx_ext)
        dst = dest / "model.onnx_data"
        if not dst.exists():
            shutil.copy2(src, dst)
            print(f"  saved {dst}")
        else:
            print(f"  exists {dst}")

def download_dataset():
    file_path = "src/rag_ai_project/movies.csv"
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


download_dataset()
download_embedding_model("nomic-ai/nomic-embed-text-v1.5")