// ====================== LOAD PAGE ======================

document.addEventListener("DOMContentLoaded", () => {

    loadForecast();

});

// ====================== LOAD FORECAST ======================

async function loadForecast() {

    try {

        const user = JSON.parse(localStorage.getItem("user"));

        if (!user) {

            window.location.href = "/login";

            return;

        }

        const response = await fetch(
            `http://127.0.0.1:5000/forecast/${user.id}`
        );

        const data = await response.json();

        console.log("Forecast Response:", data);

        if (!response.ok) {

            alert(data.message || data.error || "Unable to generate forecast.");

            document.getElementById("predictedExpense").innerText = "₹0.00";
            document.getElementById("predictedSaving").innerText = "₹0.00";

            return;

        }

        const predictedExpense = Number(data["Predicted Expense"]);
        const predictedSaving = Number(data["Predicted Saving"]);

        if (isNaN(predictedExpense) || isNaN(predictedSaving)) {

            alert("Invalid prediction received from server.");

            console.error(data);

            return;

        }

        // Update Cards

        document.getElementById("predictedExpense").innerText =
            "₹" + predictedExpense.toFixed(2);

        document.getElementById("predictedSaving").innerText =
            "₹" + predictedSaving.toFixed(2);

        // Draw Chart

        renderChart(predictedExpense, predictedSaving);

        // Warning

        showWarning(predictedExpense);

    }

    catch (error) {

        console.error("Forecast Error:", error);

        alert("Unable to connect to prediction server.");

    }

}

// ====================== CHART ======================

function renderChart(expense, saving) {

    const canvas = document.getElementById("forecastChart");

    if (!canvas) return;

    // Destroy previous chart if exists
    if (window.forecastChart) {

        window.forecastChart.destroy();

    }

    window.forecastChart = new Chart(canvas, {

        type: "bar",

        data: {

            labels: [

                "Predicted Expense",

                "Predicted Saving"

            ],

            datasets: [{

                data: [

                    expense,

                    saving

                ],

                backgroundColor: [

                    "#ef4444",

                    "#22c55e"

                ],

                borderRadius: 8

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

// ====================== WARNING ======================

function showWarning(expense) {

    if (expense > 40000) {

        alert("⚠️ Your predicted expense is high. Consider reducing unnecessary spending.");

    }

}