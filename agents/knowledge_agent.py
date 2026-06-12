from tools.retriever import retrieve_documents


def knowledge_agent(query):

    print("[Knowledge Agent] Searching enterprise documents...")

    results = retrieve_documents(query)

    return results