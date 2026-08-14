from flask import Flask, request, jsonify

app = Flask(__name__)

# Home route
@app.route('/')
@app.route('/')
def home():
    return '''
    <h1>Backend Running</h1>
    <a href="/hello">Go to Hello</a><br>
    <a href="/test">Go to Test</a><br>
    <a href="/demo">Go to Demo</a><br>
    <a href="/predict">Go to Predict</a><br>
    '''

# Practice route
@app.route('/hello')
def hello():
    return "Hello Backend"

@app.route('/test')
def test():
    return "Testing backend"

# 🔥 MAIN API (IMPORTANT) with POST request using thunder client
@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    # Get data from request
    income = data.get('income', 0)
    expenses = data.get('expenses', 0)
    savings = data.get('savings', 0)

    # Simple logic (dummy for now)
    if income > expenses and savings > 10000:
        score = 750
        decision = "Eligible"
    else:
        score = 500
        decision = "Not Eligible"

    return jsonify({
        "credit_score": score,
        "loan_status": decision
    })

#demo route for testing without POST request
@app.route('/demo')
def demo():
    data = {
        "income": 50000,
        "expenses": 20000,
        "savings": 15000
    }

    # Same logic as predict
    if data["income"] > data["expenses"] and data["savings"] > 10000:
        score = 750
        decision = "Eligible"
    else:
        score = 500
        decision = "Not Eligible"

    return {
        "credit_score": score,
        "loan_status": decision
    }

if __name__ == '__main__':
    app.run(debug=True)