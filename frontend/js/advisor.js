// ===================== LOGIN CHECK =====================

const user = JSON.parse(localStorage.getItem("user"));

if (!user) {
    window.location.href = "/login";
}

document.getElementById("username").innerText = user.name;

// ===================== LOGOUT =====================

document.getElementById("logoutBtn").addEventListener("click", () => {

    localStorage.removeItem("user");
    window.location.href = "/login";

});

// ===================== LOAD AI ADVISOR =====================

async function loadAdvisor() {

    try {

        const response = await fetch(
            `http://127.0.0.1:5000/advisor/${user.id}`
        );

        const data = await response.json();

        console.log("Advisor Response:", data);

        // If no financial data exists
        if (!response.ok) {

            alert(data.message || "Please add income and expense records first.");

            return;

        }

        // ===================== UPDATE CARDS =====================

        document.getElementById("score").innerText =
            data["Financial Score"];

        document.getElementById("health").innerText =
            data["Financial Health"];

        document.getElementById("budgetStatus").innerText =
            data["Budget Status"];

        document.getElementById("currentSavings").innerText =
            "₹" + Number(data["Current Savings"]).toFixed(2);

        if (document.getElementById("budgetLeft")) {

            document.getElementById("budgetLeft").innerText =
                "₹" + Number(data["Budget Left"]).toFixed(2);

        }

        if (document.getElementById("spendingLevel")) {

            document.getElementById("spendingLevel").innerText =
                data["Spending Level"];

        }

        document.getElementById("emergencyFund").innerText =
            "₹" + Number(data["Emergency Fund Goal"]).toFixed(2);

        document.getElementById("savingGoal").innerText =
            "₹" + Number(data["Recommended Monthly Saving"]).toFixed(2);

        document.getElementById("additionalSaving").innerText =
            "₹" + Number(data["Additional Saving Needed"]).toFixed(2);

        // ===================== RECOMMENDATIONS =====================

        const list = document.getElementById("recommendationList");

        list.innerHTML = "";

        if (data["Recommendations"] && data["Recommendations"].length > 0) {

            data["Recommendations"].forEach(item => {

                const li = document.createElement("li");

                li.innerHTML = "✅ " + item;

                list.appendChild(li);

            });

        }
        else {

            const li = document.createElement("li");

            li.innerHTML = "✅ No recommendations available.";

            list.appendChild(li);

        }

    }
    catch (error) {

        console.error("Advisor Error:", error);

        alert("Unable to load AI Advisor.");

    }

}

// ===================== START =====================

loadAdvisor();