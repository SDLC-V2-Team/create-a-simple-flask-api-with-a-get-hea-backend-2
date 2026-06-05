from flask import Flask, jsonify

app = Flask(__name__)


@app.route('/health', methods=['GET'])
def health_check():
    """Return a simple health status."""
    return jsonify({'status': 'ok'})


if __name__ == '__main__':
    # Run the Flask development server
    app.run(host='0.0.0.0', port=5000, debug=False)
