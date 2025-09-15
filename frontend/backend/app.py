from flask import Flask, render_template, request
from model import recommend_internships_ai 


app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    education = request.form.get('education', '')
    skills = request.form.get('skills', '')
    sector = request.form.get('sector', '')
    location = request.form.get('location', '')

    results = recommend_internships_ai(education, skills, sector, location)
    return render_template('results.html', results=results, no_results=(len(results) == 0))

if __name__ == '__main__':
    app.run(debug=False)
