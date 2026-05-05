from flask import Flask, request, jsonify

app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return "Flask REST API is running successfully."

# GET API (Professional greeting)
@app.route('/api/greet', methods=['GET'])
def greet():
    name = request.args.get('name', 'User')
    
    return jsonify({
        "status": "success",
        "message": f"Hello, {name}. Your request has been processed successfully."
    })

# POST API (Text processing)
@app.route('/api/process', methods=['POST'])
def process():
    data = request.get_json()

    # Error handling
    if not data or 'text' not in data:
        return jsonify({
            "status": "error",
            "message": "Invalid input. Please provide 'text' in JSON format."
        }), 400

    text = data['text']
    result = text.upper()

    return jsonify({
        "response_status": "success",
        "submitted_text": text,
        "processed_result": result,
        "message": "The given input has been processed and the result is returned in uppercase format."
    })

# Run server
if __name__ == '__main__':
    app.run(debug=True)
    