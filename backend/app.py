from flask import Flask, request, jsonify

app = Flask(__name__)

# Home route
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

# MAIN API
@app.route('/predict', methods=['POST'])
def predict():

    data = request.json

    # Get financial information
    income = data.get('income', 0)
    expenses = data.get('expenses', 0)
    savings = data.get('savings', 0)
    debt = data.get('debt', 0)
    missed_payments = data.get('missed_payments', 0)
    employment_years = data.get('employment_years', 0)

    # -----------------------------
    # 1. Calculate monthly surplus
    # -----------------------------

    surplus = income - expenses - debt

    # -----------------------------
    # 2. Start with base score
    # -----------------------------

    score = 500

    # -----------------------------
    # 3. Income vs expenses
    # -----------------------------

    if income > 0:

        expense_ratio = expenses / income

        if expense_ratio < 0.40:
            score += 100

        elif expense_ratio < 0.60:
            score += 50

        elif expense_ratio > 0.80:
            score -= 50

    # -----------------------------
    # 4. Savings
    # -----------------------------

    if savings >= income * 6:
        score += 100

    elif savings >= income * 3:
        score += 50

    elif savings < income:
        score -= 50

    # -----------------------------
    # 5. Debt
    # -----------------------------

    if income > 0:

        debt_ratio = debt / income

        if debt_ratio < 0.20:
            score += 75

        elif debt_ratio < 0.40:
            score += 25

        elif debt_ratio > 0.50:
            score -= 75

    # -----------------------------
    # 6. Missed payments
    # -----------------------------

    if missed_payments == 0:
        score += 100

    elif missed_payments <= 2:
        score += 25

    else:
        score -= 100

    # -----------------------------
    # 7. Employment stability
    # -----------------------------

    if employment_years >= 5:
        score += 50

    elif employment_years >= 2:
        score += 25

    # -----------------------------
    # Keep score within range
    # -----------------------------

    score = max(300, min(score, 850))

    # -----------------------------
    # Loan decision
    # -----------------------------

    if score >= 700:
        decision = "Eligible"

    elif score >= 600:
        decision = "Review"

    else:
        decision = "Not Eligible"

    # -----------------------------
    # Return result
    # -----------------------------

    return jsonify({
        "credit_score": score,
        "loan_status": decision,
        "monthly_surplus": surplus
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