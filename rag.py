INSTRUCTIONS = """
Your task is to provide movie suggestions based on the movie description provided by the user.

Use the provided movie options to select a match as accurately as you can, as well as the reason for the selection. 
If no movies were provided or none match the user criteria well enough, respond with "I'm sorry, but no movies seem to match your description."
"""

PROMPT_TEMPLATE = """
Ideal movie description:
{description}

Relevant movies:
{context}
"""

class RAGBase:
    def __init__(
        self,
        index,
        llm_client,
        instructions=INSTRUCTIONS,
        prompt_template=PROMPT_TEMPLATE,
        model="gpt-5.4-mini"
    ):
        self.index = index
        self.llm_client = llm_client
        self.instructions = instructions
        self.prompt_template = prompt_template
        self.model = model

    def search(self, movie_description, num_results=10):
        return self.index.search(
            movie_description,
            boost_dict={"overview": 1.0, "genres": 1.0, "keywords": 1.0},
            num_results=num_results
        )

    def build_relevant_movies_context(self, search_results):
        lines = []
        for movie in search_results:
            lines.append("Title: " + movie["original_title"])
            lines.append("Genres: " + movie["genres"])
            lines.append("Basic plot: " + movie["overview"])
            lines.append("Runtime: " + str(movie["runtime"]))
        return "\n".join(lines).strip()

    def build_prompt(self, description, search_results):
        context = self.build_relevant_movies_context(search_results)
        prompt = PROMPT_TEMPLATE.format(
            description=description,
            context=context
        )
        return prompt.strip()

    def llm(self, movie_description):
        message_history = [
            {"role": "developer", "content": INSTRUCTIONS},
            {"role": "user", "content": movie_description}
        ]

        response = self.llm_client.responses.create(
            model="gpt-5.4-mini",
            input=message_history
        )

        return response.output_text

    def rag(self, query):
        search_results = self.search(query)
        prompt = self.build_prompt(query, search_results)
        answer = self.llm(prompt)
        return answer