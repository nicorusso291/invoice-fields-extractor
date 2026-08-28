from flask import Flask, request, jsonify
import your_script
import tempfile
import os
import json
from google.oauth2 import service_account
import google.generativeai as genai

app = Flask(__name__)

with app.app_context():
    path = r"C:\Users\nicol\PycharmProjects\invoice-fields-extractor\poppler-23.11.0\Library\bin"
    os.environ["PATH"] += os.pathsep + path
    API_KEY = os.environ.get('GOOGLE_API_KEY')
    CREDENTIALS = service_account.Credentials.from_service_account_file('google_key.json')
    genai.configure(api_key=API_KEY, credentials=CREDENTIALS)
    generation_config = json.load(open('genai_config.json'))
    safety_settings = json.load(open('safety_settings.json'))
    model = genai.GenerativeModel(model_name="gemini-pro-vision",
                                  generation_config=generation_config,
                                  safety_settings=safety_settings)


@app.route('/process_document', methods=['POST'])
def process_document():
    if 'document' not in request.files:
        return jsonify({"error": "No document part"}), 400

    file = request.files['document']

    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if file:
        temp = tempfile.NamedTemporaryFile(delete=False)
        file.save(temp.name)
        result = your_script.process_document(temp.name, model)
        os.unlink(temp.name)
        return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True)
