import os

DOCS_PATH = "data/company_docs"


def retrieve_documents(query):

    results = []

    query_words = query.lower().split()

    for filename in os.listdir(DOCS_PATH):

        filepath = os.path.join(DOCS_PATH, filename)

        with open(filepath, "r", encoding="utf-8") as file:

            content = file.read()

            content_lower = content.lower()

            score = 0

            for word in query_words:
                if word in content_lower:
                    score += 1

            if score > 0:
                results.append({
                    "filename": filename,
                    "content": content,
                    "score": score
                })

    results = sorted(
        results,
        key=lambda x: x["score"],
        reverse=True
    )

    return results[:2]