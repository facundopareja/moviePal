# MoviePal

This is a self-driven project started after finishing DataTalks's 2026 LLM ZoomCamp. It's meant as both a showcase of AI-based design and a final test of what I learned.

No AI was used for the coding itself or to design the project's architecture. Some code from LLM ZoomCamp was used as provided.

## Concept

This is an agent that provides movie suggestions based off the user's descriptions of the kind of movie they want to watch. 

## Dataset

The dataset was found in Kaggle and can be checked [here](https://www.kaggle.com/datasets/figolm10/movie-dataset).

## Description

Initially only a very basic text-based retrieval + generation is implemented.

The movies dataset will be retrieved, parsed and stored in memory (chunking isn't really necessary so far)
The user can then ask moviePal for movie suggestions based on a prompt.

## How to run

You should have uv installed to run this project. As a first step, retrieve the dataset
`uv run setup.py`
Then run the code inside the **retrieval** notebook. The last cell allows for asking for movie suggestions.

## Next steps

- Document quality is not good enough, some reviews are needed for each movie.
- A hybrid search will be applied to combine both results.
- The documents should be stored in a proper, production-grade vector database.
