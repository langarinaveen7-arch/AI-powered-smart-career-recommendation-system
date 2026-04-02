from flask import Flask, request, jsonify, send_from_directory
import anthropic

app = Flask(__name__)

@app.route('/')
def index():
    return send_from_directory('.', 'career_recommender.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    client = anthropic.Anthropic(api_key="AIzaSyDsKdkNk8yEbsK4X44yHVBkf4SewipHU0g")
    data = request.json
    msg = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4000,
        messages=[{"role": "user", "content": data['prompt']}]
    )
    return jsonify({"result": msg.content[0].text})

if __name__ == '__main__':
    app.run(debug=True)