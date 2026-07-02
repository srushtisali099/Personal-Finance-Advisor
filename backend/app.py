

from flask import Flask, jsonify, render_template
from flask_cors import CORS
import pandas as pd

from model_loader import expense_model

# =========================
# BLUEPRINTS
# =========================
from routes.prediction import prediction_bp
from routes.advisor import advisor_bp

from services.finance_core import get_user_financial_data

# =========================
# FLASK APP
# =========================
app = Flask(
    __name__,
    template_folder="../frontend",
    static_folder="../frontend"
)

CORS(app)

# =========================
# REGISTER BLUEPRINTS
# =========================
app.register_blueprint(prediction_bp)
app.register_blueprint(advisor_bp)

# =========================
# FRONTEND ROUTES
# =========================
@app.route("/")
def register():
    return render_template("register.html")


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/income")
def income():
    return render_template("income.html")


@app.route("/expense")
def expense():
    return render_template("expense.html")


@app.route("/forecast-page")
def forecast_page():
    return render_template("forecast.html")


@app.route("/advisor-page")
def advisor_page():
    return render_template("advisor.html")


# =========================
# FORECAST API
# =========================
@app.route("/forecast/<int:user_id>", methods=["GET"])
def forecast(user_id):

    try:

        data = get_user_financial_data(user_id)

        income = data["income"]
        expenses = data["expenses"]
        total_expense = data["total_expense"]

        if income <= 0:
            return jsonify({
                "message": "Please add income data first."
            }), 400

        if total_expense <= 0:
            return jsonify({
                "message": "Please add expense data first."
            }), 400

        categories = {
            "Rent": expenses.get("Rent", 0),
            "Food": expenses.get("Food", 0),
            "Shopping": expenses.get("Shopping", 0),
            "Utilities": expenses.get("Utilities", 0),
            "Travel": expenses.get("Travel", 0),
            "Entertainment": expenses.get("Entertainment", 0),
            "Health": expenses.get("Health", 0),
            "Other": expenses.get("Other", 0)
        }

        input_data = pd.DataFrame([{
            "Income": income,
            "Rent": categories["Rent"],
            "Food": categories["Food"],
            "Shopping": categories["Shopping"],
            "Utilities": categories["Utilities"],
            "Travel": categories["Travel"],
            "Entertainment": categories["Entertainment"],
            "Health": categories["Health"],
            "Other": categories["Other"],
            "Total_Expense": total_expense
        }])

        predicted_expense = max(
            0,
            float(expense_model.predict(input_data)[0])
        )

        predicted_saving = max(
            0,
            income - predicted_expense
        )

        return jsonify({

            "Income": round(income, 2),
            "Actual Expense": round(total_expense, 2),
            "Predicted Expense": round(predicted_expense, 2),
            "Predicted Saving": round(predicted_saving, 2)

        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)