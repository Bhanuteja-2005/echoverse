from memory import retrieve_memory

def get_context(query):
    memories = retrieve_memory(query)

    context = ""
    for mem in memories:
        context += f"- {mem['text']}\n"

    return context