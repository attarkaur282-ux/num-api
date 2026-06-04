from flask import Flask, jsonify, request
import csv
import os

app = Flask(__name__)

# ========== OWNER INFO ==========
OWNER = "@notxsatvir"
DEVELOPER = "@notxsatvir"
CHANNEL = "https://t.me/freehackingg"
API_VERSION = "2.0.0"

# ========== CONFIGURATION ==========
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "data.csv")

def search_number(number):
    """Search phone number in CSV file"""
    results = []
    
    if not os.path.exists(CSV_FILE):
        return results
    
    with open(CSV_FILE, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row.get("phoneNumber") == number:
                results.append(row)
    
    return results

# ========== ROUTES ==========
@app.route("/")
def home():
    return jsonify({
        "success": True,
        "api": "Number Info API",
        "owner": OWNER,
        "developer": DEVELOPER,
        "channel": CHANNEL,
        "version": API_VERSION,
        "status": "running",
        "endpoints": {
            "GET /": "API Information",
            "GET /health": "Health Check",
            "GET /search?number=NUMBER": "Search phone number details"
        },
        "usage": "/search?number=9876543210",
        "note": "Phone numbers must be exactly 10 digits"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "owner": OWNER,
        "developer": DEVELOPER,
        "channel": CHANNEL,
        "timestamp": __import__('datetime').datetime.now().isoformat()
    })

@app.route("/search")
def search():
    try:
        number = request.args.get("number")
        
        if not number:
            return jsonify({
                "success": False,
                "error": "Number parameter required",
                "owner": OWNER,
                "channel": CHANNEL,
                "usage": "/search?number=9876543210"
            }), 400
        
        # Validate phone number (10 digits)
        if not number.isdigit() or len(number) != 10:
            return jsonify({
                "success": False,
                "error": "Invalid phone number. Please provide 10 digits only.",
                "provided": number,
                "owner": OWNER,
                "channel": CHANNEL
            }), 400
        
        results = search_number(number)
        
        if results:
            return jsonify({
                "success": True,
                "owner": OWNER,
                "developer": DEVELOPER,
                "channel": CHANNEL,
                "total": len(results),
                "number": number,
                "data": results
            })
        
        return jsonify({
            "success": False,
            "error": "No data found for this number",
            "number": number,
            "owner": OWNER,
            "channel": CHANNEL,
            "message": "This number is not in our database"
        }), 404
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e),
            "owner": OWNER,
            "channel": CHANNEL
        }), 500

@app.errorhandler(404)
def not_found(e):
    return jsonify({
        "success": False,
        "error": "Endpoint not found",
        "owner": OWNER,
        "channel": CHANNEL,
        "available_endpoints": ["/", "/health", "/search?number=NUMBER"]
    }), 404

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print("="*50)
    print("📱 NUMBER INFO API")
    print(f"👑 Owner: {OWNER}")
    print(f"📢 Channel: {CHANNEL}")
    print("="*50)
    app.run(host='0.0.0.0', port=port, debug=False)