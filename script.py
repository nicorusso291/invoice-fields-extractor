from flask import Flask, request, jsonify
import your_script
import tempfile
import os

app = Flask(__name__)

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
        result = your_script.process_document(temp.name)
        os.unlink(temp.name)
        return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
