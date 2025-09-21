from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder='frontend')

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

# API endpoints
@app.route('/api/verify', methods=['POST'])
def verify_certificate():
    """
    Endpoint to verify certificate data.
    Expects JSON with certificate info.
    """
    data = request.get_json()
    
    # TODO: Add real verification logic here using your modules
    
    # Dummy response for now
    return jsonify({
        "status": "ok",
        "message": "Verification logic here",
        "input_data": data
    })

# Serve other frontend assets like CSS, JS
@app.route('/<path:path>')
def serve_static_file(path):
    return send_from_directory(app.static_folder, path)

if __name__ == '__main__':
    app.run(debug=True)
