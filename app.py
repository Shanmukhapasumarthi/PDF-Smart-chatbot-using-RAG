from flask import Flask, render_template, request, jsonify
from src.data_loader import load_all_documents
from src.vectorstore import FaissVectorStore
from src.search import RAGSearch

app = Flask(__name__)

# ------------------------
# Initialize RAG Pipeline
# ------------------------

docs = load_all_documents("data")

store = FaissVectorStore("faiss_store")
store.load()

rag_search = RAGSearch()


# ------------------------
# Home Page
# ------------------------

@app.route("/")
def home():
    return render_template("index.html")


# ------------------------
# Ask Question
# ------------------------

@app.route("/ask", methods=["POST"])
def ask():

    user_query = request.json.get("query")

    print("User query received:", user_query)

    result = rag_search.search_and_summarize(user_query, top_k=3)

    print("Generated answer:", result)

    return jsonify({"answer": result})


if __name__ == "__main__":
    app.run(debug=True)