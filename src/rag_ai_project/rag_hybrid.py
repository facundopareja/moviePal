import numpy as np

from rag import INSTRUCTIONS, PROMPT_TEMPLATE, RAGBase


class RAGHybrid(RAGBase):

    def __init__(
        self,
        index,
        vindex,
        llm_client,
        embedding_model,
        instructions=INSTRUCTIONS,
        prompt_template=PROMPT_TEMPLATE,
        model="gpt-5.4-mini"
    ):
        super().__init__(index, llm_client,
                         instructions, prompt_template, model)
        self.vindex = vindex
        self.embedding_model = embedding_model

    def vector_search(self, movies, movie_description, num_results=10):
        v_query = self.embedding_model.encode(movie_description)
        scores = self.vindex.dot(v_query)
        top5 = np.argsort(-scores)[:num_results]
        return [movies[_id] for _id in top5]

    def hybrid_search(self, movies, movie_description, num_results):
        keyword_search_results = super.search(movie_description, num_results)
        vector_search_results = self.vector_search(movies, movie_description, num_results)