from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from faq_data import faq_data

# Load model once (IMPORTANT)
model = SentenceTransformer("all-MiniLM-L6-v2")

# Prepare FAQ corpus
questions = []
answers = []

for faq in faq_data:
    questions.append(faq["question"])
    answers.append(faq["answer"])

    for v in faq["variations"]:
        questions.append(v)
        answers.append(faq["answer"])

# Precompute embeddings
question_embeddings = model.encode(questions)


def get_faq_answer(query: str):
    query_embedding = model.encode([query])

    similarities = cosine_similarity(query_embedding, question_embeddings)[0]

    best_match_index = similarities.argmax()
    best_score = similarities[best_match_index]

    # Threshold (IMPORTANT tuning parameter)
    if best_score > 0.7:
        return answers[best_match_index]

    return None