import json
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')

def recommend_internships_ai(education, skills, sector, location):
    user_input = f"{education}, {skills}, {sector}, {location}"
    user_embedding = model.encode(user_input, convert_to_tensor=True)

    with open("internships.json", "r") as f:
        internships = json.load(f)

    scored = []
    for i in internships:
        internship_text = f"{i['title']}, {i['description']}, {i['sector']}, {i['location']}"
        internship_embedding = model.encode(internship_text, convert_to_tensor=True)
        score = util.cos_sim(user_embedding, internship_embedding).item()

        scored.append({
            "title": i["title"],
            "description": i["description"],
            "location": i["location"],
            "sector": i["sector"],
            "apply_link": i["apply_link"],
            "score": round(score * 100, 2)
        })

    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:5]
