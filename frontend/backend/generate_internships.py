import json

# Sample data to rotate through
titles = ["Python Developer", "Marketing", "Data Analyst", "UI/UX Designer", "HR", "Finance", "Content Writer", "Cybersecurity", "Machine Learning", "Operations"]
locations = ["Bengaluru", "Delhi", "Mumbai", "Hyderabad", "Pune", "Chennai", "Kolkata", "Noida", "Ahmedabad", "Jaipur"]
sectors = ["Software", "Marketing", "Data Science", "Design", "Human Resources", "Finance", "Content", "Cybersecurity", "Artificial Intelligence", "Operations"]

# Generate 100 internships
internships = []
for i in range(100):
    idx = i % 10  # Rotate through sample data
    internships.append({
        "title": f"{titles[idx]} Intern",
        "description": f"Work on {sectors[idx].lower()} projects and gain hands-on experience.",
        "location": locations[idx],
        "sector": sectors[idx],
        "apply_link": f"https://www.internshala.com/internships/detail/{titles[idx].lower().replace(' ', '-')}-intern-{i}"
    })

# Save to internships.json
with open("internships.json", "w") as f:
    json.dump(internships, f, indent=2)

print("✅ internships.json file created with 100 entries.")
