def generate_budget_recommendation(income, expenses):

    """
    Central financial logic engine (single source of truth)
    """

    # -----------------------------
    # SAFE CATEGORY EXTRACTION
    # -----------------------------
    rent = float(expenses.get("Rent", 0))
    food = float(expenses.get("Food", 0))
    shopping = float(expenses.get("Shopping", 0))
    utilities = float(expenses.get("Utilities", 0))
    travel = float(expenses.get("Travel", 0))
    entertainment = float(expenses.get("Entertainment", 0))
    health = float(expenses.get("Health", 0))
    other = float(expenses.get("Other", 0))

    # -----------------------------
    # TOTAL EXPENSE
    # -----------------------------
    total_expense = sum([
        rent, food, shopping,
        utilities, travel,
        entertainment, health,
        other
    ])

    # -----------------------------
    # BASIC SAFETY CHECK
    # -----------------------------
    if income <= 0:
        return {
            "Financial Score": 0,
            "Financial Health": "No Data",
            "Budget Status": "No Data",
            "Income": 0,
            "Total Expense": 0,
            "Current Savings": 0,
            "Saving Percentage": 0,
            "Expense Percentage": 0,
            "Emergency Fund Goal": 0,
            "Recommended Monthly Saving": 0,
            "Additional Saving Needed": 0,
            "Recommendations": [
                "Please add income and expense data first."
            ]
        }

    # -----------------------------
    # CORE METRICS
    # -----------------------------
    savings = income - total_expense
    saving_percent = (savings / income) * 100
    expense_percent = (total_expense / income) * 100

    # -----------------------------
    # FINANCIAL SCORE
    # -----------------------------
    score = 100

    # 🚨 CRITICAL FIX: Negative savings penalty
    if savings < 0:
        score -= 50

    # Expense-based penalty
    if expense_percent >= 100:
        score -= 35
    elif expense_percent >= 90:
        score -= 25
    elif expense_percent >= 80:
        score -= 15
    elif expense_percent >= 70:
        score -= 8

    # Saving-based penalty (FIXED LOGIC)
    if savings < 0:
        pass  # already penalized above
    elif saving_percent < 5:
        score -= 25
    elif saving_percent < 10:
        score -= 15
    elif saving_percent < 20:
        score -= 10

    # Category risk penalties
    if rent > income * 0.35:
        score -= 10
    if food > income * 0.20:
        score -= 8
    if shopping > income * 0.15:
        score -= 10
    if utilities > income * 0.10:
        score -= 5
    if travel > income * 0.10:
        score -= 5
    if entertainment > income * 0.10:
        score -= 5
    if health > income * 0.15:
        score -= 3

    # Clamp score
    score = max(0, min(100, score))

    # -----------------------------
    # HEALTH STATUS
    # -----------------------------
    if score >= 90:
        health_status = "Excellent"
    elif score >= 75:
        health_status = "Good"
    elif score >= 60:
        health_status = "Average"
    elif score >= 40:
        health_status = "Needs Improvement"
    else:
        health_status = "Critical"

    # -----------------------------
    # BUDGET STATUS
    # -----------------------------
    if expense_percent <= 60:
        budget_status = "Excellent"
    elif expense_percent <= 75:
        budget_status = "Good"
    elif expense_percent <= 90:
        budget_status = "Average"
    else:
        budget_status = "Poor"

    # -----------------------------
    # RECOMMENDATIONS
    # -----------------------------
    recommendations = []

    if savings < 0:
        recommendations.append("You are spending more than your income. Immediate correction needed.")

    if saving_percent < 20:
        recommendations.append("Try to save at least 20% of your income.")

    if rent > income * 0.35:
        recommendations.append("High rent burden detected.")

    if food > income * 0.20:
        recommendations.append("Food spending is high.")

    if shopping > income * 0.15:
        recommendations.append("Reduce shopping expenses.")

    if utilities > income * 0.10:
        recommendations.append("Utility expenses slightly high.")

    if travel > income * 0.10:
        recommendations.append("Travel expenses high.")

    if entertainment > income * 0.10:
        recommendations.append("Reduce entertainment spending.")

    if health > income * 0.15:
        recommendations.append("Health expenses are high.")

    # Positive reinforcement
    if saving_percent >= 30:
        recommendations.append("Excellent savings habit.")
    if expense_percent <= 70:
        recommendations.append("Spending under control.")

    # -----------------------------
    # FINANCIAL GOALS
    # -----------------------------
    emergency_fund = income * 6
    saving_goal = income * 0.20
    additional_required = max(0, saving_goal - max(0, savings))

    # remove duplicates
    recommendations = list(dict.fromkeys(recommendations))

    return {
        "Financial Score": round(score),
        "Financial Health": health_status,
        "Budget Status": budget_status,
        "Income": round(income, 2),
        "Total Expense": round(total_expense, 2),
        "Current Savings": round(savings, 2),
        "Saving Percentage": round(saving_percent, 2),
        "Expense Percentage": round(expense_percent, 2),
        "Emergency Fund Goal": round(emergency_fund, 2),
        "Recommended Monthly Saving": round(saving_goal, 2),
        "Additional Saving Needed": round(additional_required, 2),
        "Recommendations": recommendations
    }