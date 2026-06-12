from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os


def retrieve_documents_tfidf(query):

    documents = []
    filenames = []

    data_folder = "data/company_docs"

    for file in os.listdir(data_folder):

        if file.endswith(".txt"):

            path = os.path.join(
                data_folder,
                file
            )

            with open(
                path,
                "r",
                encoding="utf-8"
            ) as f:

                documents.append(
                    f.read()
                )

                filenames.append(
                    file
                )

    corpus = documents + [query]

    vectorizer = TfidfVectorizer()

    matrix = vectorizer.fit_transform(
        corpus
    )

    query_vector = matrix[-1]

    document_vectors = matrix[:-1]

    similarities = cosine_similarity(
        query_vector,
        document_vectors
    )[0]

    results = []

    for i in range(
        len(filenames)
    ):

        results.append({

            "filename":
                filenames[i],

            "score":
                round(
                    similarities[i],
                    4
                ),

            "content":
                documents[i]
        })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results[:3]