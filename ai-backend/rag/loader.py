import os


def load_documents():

    documents = []

    docs_path = "/home/localadmin/Desktop/GitHub/observAI/ai-backend/rag_docs"

    for file in os.listdir(docs_path):

        if file.endswith(".txt"):

            with open(
                os.path.join(docs_path, file),
                "r"
            ) as f:

                text = f.read()

                documents.append({

                    "filename": file,

                    "content": text

                })

    return documents
