from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import json
import numpy as np
import os
import pickle

model = SentenceTransformer("all-MiniLM-L6-v2")

def load_course_data():
    data_path = os.path.join(os.path.dirname(__file__), "data", "recommendations_all_combinations.json")
    with open(data_path, encoding="utf-8") as f:
        full_data = json.load(f)

    # Flatten
    all_courses = []
    for level_data in full_data.values():
        for topic_courses in level_data.values():
            all_courses.extend(topic_courses)

    return all_courses

def get_course_texts():
    courses = load_course_data()
    texts = []

    for course in courses:
        title = course.get("Title", "")
        rating = course.get("Rating", "-")
        duration = course.get("Duration", "-")
        level = course.get("Level", "-")
        certificate = course.get("Certificate_Type", "-")

        summary = f"{title} — Rating: {rating}, Duration: {duration}, Level: {level}, Certificate: {certificate}"
        texts.append(summary)

    return texts

def cache_embeddings():
    index_path = os.path.join(os.path.dirname(__file__), "embeddings", "index.pkl")

    if os.path.exists(index_path):
        with open(index_path, "rb") as f:
            texts, vectors = pickle.load(f)
    else:
        texts = get_course_texts()
        vectors = model.encode(texts, convert_to_numpy=True)
        with open(index_path, "wb") as f:
            pickle.dump((texts, vectors), f)

    return texts, vectors

def get_top_k_context(user_query, k=3):
    texts, vectors = cache_embeddings()
    query_embed = model.encode([user_query], convert_to_numpy=True)
    sims = cosine_similarity(query_embed, vectors)[0]
    top_k = np.argsort(sims)[-k:][::-1]
    return [texts[i] for i in top_k]
