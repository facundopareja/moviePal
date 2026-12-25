# MoviePal

This is a self-driven project started after finishing DataTalks's 2026 LLM ZoomCamp. It's meant as both a showcase of AI-based design and a final test of what I learned.

No AI was used for the coding itself or to design the project's architecture.

## Concept

This is an agent that provides movie suggestions based off the user's descriptions of the kind of movie they want to watch. 

## Dataset

The dataset was found in Kaggle and can be checked [here](https://www.kaggle.com/datasets/figolm10/movie-dataset).

## Description

Initially only a basic text-based search is implemented.

The movies dataset will be retrieved, chunked, parsed and stored in memory.
The user can then make queries and get an answer.

## How to run

You should have uv installed to run this project. As a first step, retrieve the dataset
`uv run setup.py`
Then run the code inside the **retrieval** notebook.

## Next steps

- The documents should be stored in a proper, production-grade vector database.
- Vector search will be implemented.
- A hybrid search will be applied to combine both results.