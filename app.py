from flask import Flask, request, jsonify
import openai

app = Flask(__name__)
openai.api_key = "YOUR_API_KEY"

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    prompt = f"""Create a professional resume summary and cover letter for:
Skills: {data.get('skills')}
Experience: {data.get('experience')}
Job Role: {data.get('role')}
"""

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )

    return jsonify({"result": response.choices[0].message.content})

if __name__ == '__main__':
    app.run(debug=True)
