from flask import Flask, request, jsonify
from main_bot import run_bot

app = Flask(__name__)

@app.route('/run-bot', methods=['POST'])
def api_run_bot():
    """
    API endpoint to trigger the bot automation.
    Accepts POST requests and returns the automation result as JSON.
    """
    try:
        print("🚀 API triggered - Running bot automation...")
        result = run_bot()  # Call the main bot
        return jsonify(result), 200
    
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"❌ API Error: {str(e)}"
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """
    Simple health check endpoint to verify the API is running.
    """
    return jsonify({
        "status": "healthy",
        "message": "✅ Bot API is running"
    }), 200

if __name__ == '__main__':
    print("🌐 Starting Flask API on http://127.0.0.1:5000")
    print("📍 POST to /run-bot to trigger automation")
    print("📍 GET /health to check API status")
    app.run(debug=True, port=5000)