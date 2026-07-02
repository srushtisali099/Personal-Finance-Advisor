// ====================== Check Login ======================

const user = JSON.parse(localStorage.getItem("user"));

if (!user) {
    window.location.href = "/login";
}

// Show username
document.getElementById("username").innerText = user.name;


// ====================== Logout ======================

document.getElementById("logoutBtn").addEventListener("click", function () {

    localStorage.removeItem("user");
    window.location.href = "/login";

});


// ====================== Fetch Dashboard Data ======================

let dashboardData = null;

async function loadDashboard() {

    try {

        const response = await fetch(`http://127.0.0.1:8000/dashboard/${user.id}`);
        dashboardData = await response.json();

        document.getElementById("income").innerText = "₹" + dashboardData.total_income;
        document.getElementById("expense").innerText = "₹" + dashboardData.total_expense;
        document.getElementById("savings").innerText = "₹" + dashboardData.savings;

    }
    catch (error) {
        console.error("Dashboard Error:", error);
    }
}


// ====================== Expense Pie Chart (FIXED) ======================

async function loadExpenseChart() {

    try {

        // 🔥 FIX: user-specific endpoint (VERY IMPORTANT)
        const response = await fetch(`http://127.0.0.1:8000/expense/category-summary/${user.id}`);

        const data = await response.json();

        const labels = data.map(item => item.category);
        const amounts = data.map(item => item.total);

        const ctx = document.getElementById("expenseChart");

        new Chart(ctx, {

            type: "pie",

            data: {

                labels: labels,

                datasets: [{

                    data: amounts,

                    backgroundColor: [
                        "#3B82F6",
                        "#EF4444",
                        "#10B981",
                        "#F59E0B",
                        "#8B5CF6",
                        "#06B6D4"
                    ]

                }]

            },

            options: {

                responsive: true,

                plugins: {

                    legend: {
                        position: "bottom"
                    }

                }

            }

        });

    }
    catch (error) {
        console.error("Pie Chart Error:", error);
    }
}


// ====================== Savings Bar Chart ======================

async function loadSavingsChart() {

    try {

        const data = dashboardData; // reuse (FIXED)

        const ctx = document.getElementById("savingsChart");

        new Chart(ctx, {

            type: "bar",

            data: {

                labels: ["Income", "Expense", "Savings"],

                datasets: [{

                    label: "Amount",

                    data: [
                        data.total_income,
                        data.total_expense,
                        data.savings
                    ]

                }]

            },

            options: {

                responsive: true,

                plugins: {
                    legend: {
                        display: false
                    }
                },

                scales: {
                    y: {
                        beginAtZero: true
                    }
                }

            }

        });

    }
    catch (error) {
        console.error("Bar Chart Error:", error);
    }
}


// ====================== Load Everything ======================

async function initDashboard() {
    await loadDashboard();
    await loadExpenseChart();
    await loadSavingsChart();
}

initDashboard();