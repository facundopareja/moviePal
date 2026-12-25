INSTRUCTIONS = """
Your task is to provide movie suggestions based on the movie description provided by the user.

Use the provided movie options to select a match as accurately as you can, as well as the reason for the selection. 
If no movies were provided or none match the user criteria well enough, respond with "I'm sorry, but no movies seem to match your description."
"""

USER_PROMPT_TEMPLATE = """
Ideal movie description:
{description}

Relevant movies:
{context}
"""

def build_relevant_movies_context(search_results):
    lines = []
    for movie in search_results:
        lines.append("Title: " + movie["original_title"])
        lines.append("Genres: " + movie["genres"])
        lines.append("Basic plot: " + movie["overview"])
        lines.append("Runtime: " + str(movie["runtime"]))
    return "\n".join(lines).strip()

def build_prompt(description, search_results):
    context = build_relevant_movies_context(search_results)
    prompt = USER_PROMPT_TEMPLATE.format(
        description=description,
        context=context
    )
    return prompt.strip()