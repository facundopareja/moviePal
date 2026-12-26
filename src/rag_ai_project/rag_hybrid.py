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

    def rrff(search_results, k=1, num_results=10):
        scores = {}
        doc_map = {}

        for results in search_results:
            for rank, doc in enumerate(results):
                key = doc["overview"]
                if key not in scores:
                    scores[key] = 0
                    doc_map[key] = doc
                scores[key] += 1 / (k + rank + 1)

        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        return [doc_map[key] for key, _ in ranked[:num_results]]

    def hybrid_search(self, movies, movie_description, num_results):
        keyword_search_results = super.search(movie_description, num_results)
        vector_search_results = self.vector_search(movies, movie_description, num_results)
        return self.rrff([keyword_search_results, vector_search_results])