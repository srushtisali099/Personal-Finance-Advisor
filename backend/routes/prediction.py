from flask import Blueprint, jsonify
import pandas as pd

from services.finance_core import get_user_financial_data
from model_loader import expense_model, saving_model
from services.budget_engine import generate_budget_recommendation

prediction_bp = Blueprint("prediction", __name__)


# ============================
# ADVISOR API (FINAL CLEAN)
# ============================
@prediction_bp.route("/advisor/<int:user_id>", methods=["GET"])
def advisor(user_id):

    try:

        # ============================
        # SINGLE SOURCE OF TRUTH
        # ============================
        data = get_user_financial_data(user_id)

        income = data["income"]
        expenses = data["expenses"]
        total_expense = data["total_expense"]

        # ----------------------------
        # VALIDATION
        # ----------------------------
        if income <= 0 or total_expense <= 0:
            return jsonify({
                "message": "Please add income and expense records first."
            }), 400

        # ----------------------------
        # SAFE CATEGORY MAPPING
        # ----------------------------
        rent = expenses.get("Rent", 0)
        food = expenses.get("Food", 0)
        shopping = expenses.get("Shopping", 0)
        utilities = expenses.get("Utilities", 0)
        travel = expenses.get("Travel", 0)
        entertainment = expenses.get("Entertainment", 0)
        health = expenses.get("Health", 0)
        other = expenses.get("Other", 0)

        # ----------------------------
        # ML INPUT
        # ----------------------------
        input_df = pd.DataFrame([{

            "Income": income,
            "Rent": rent,
            "Food": food,
            "Shopping": shopping,
            "Utilities": utilities,
            "Travel": travel,
            "Entertainment": entertainment,
            "Health": health,
            "Other": other,
            "Total_Expense": total_expense

        }])

        # ----------------------------
        # ML PREDICTIONS
        # ----------------------------
        predicted_expense = max(
            0,
            float(expense_model.predict(input_df)[0])
        )

        predicted_saving = max(
            0,
            float(saving_model.predict(input_df)[0])
        )

        # ----------------------------
        # BUDGET ENGINE
        # ----------------------------
        expense_data = {

            "Rent": rent,
            "Food": food,
            "Shopping": shopping,
            "Utilities": utilities,
            "Travel": travel,
            "Entertainment": entertainment,
            "Health": health,
            "Other": other

        }

        budget_result = generate_budget_recommendation(
            income,
            expense_data
        )

        # ----------------------------
        # FINAL CALCULATIONS
        # ----------------------------
        budget_left = income - total_expense

        expense_percent = budget_result["Expense Percentage"]

        if expense_percent > 80:
            spending_level = "High"
        elif expense_percent > 50:
            spending_level = "Moderate"
        else:
            spending_level = "Safe"

        # ----------------------------
        # RESPONSE
        # ----------------------------
        return jsonify({

            "Income": round(income, 2),
            "Total Expense": round(total_expense, 2),
            "Predicted Expense": round(predicted_expense, 2),
            "Predicted Saving": round(predicted_saving, 2),

            "Financial Score": budget_result["Financial Score"],
            "Financial Health": budget_result["Financial Health"],
            "Budget Status": budget_result["Budget Status"],

            "Current Savings": budget_result["Current Savings"],
            "Budget Left": round(budget_left, 2),
            "Spending Level": spending_level,

            "Emergency Fund Goal": budget_result["Emergency Fund Goal"],
            "Recommended Monthly Saving": budget_result["Recommended Monthly Saving"],
            "Additional Saving Needed": budget_result["Additional Saving Needed"],

            "Recommendations": budget_result["Recommendations"]

        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500