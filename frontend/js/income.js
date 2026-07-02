const user = JSON.parse(localStorage.getItem("user"));

// Redirect if not logged in
if (!user) {
    window.location.href = "/login";
}

// Show username
document.getElementById("username").innerText = user.name;

// -------------------- Logout --------------------
document.getElementById("logoutBtn").addEventListener("click", function () {
    localStorage.removeItem("user");
    window.location.href = "/login";
});


// -------------------- Add Income --------------------
document.getElementById("incomeForm").addEventListener("submit", async function (e) {
    e.preventDefault();

    const source = document.getElementById("source").value;
    const amount = document.getElementById("amount").value;
    const date = document.getElementById("date").value;

    try {
        const response = await fetch("http://127.0.0.1:8000/income", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                user_id: user.id,
                source: source,
                amount: parseFloat(amount),
                date: date
            })
        });

        const data = await response.json();

        alert(data.message);

        document.getElementById("incomeForm").reset();

        loadIncome(); // refresh table

    } catch (error) {
        console.error("Error adding income:", error);
        alert("Failed to add income");
    }
});


// -------------------- Load Income (ONLY logged-in user) --------------------
async function loadIncome() {
    try {
        const response = await fetch(
            `http://127.0.0.1:8000/income/${user.id}`
        );

        const incomes = await response.json();

        const table = document.getElementById("incomeTable");

        table.innerHTML = "";

        if (!incomes || incomes.length === 0) {
            table.innerHTML = `
                <tr>
                    <td colspan="5" style="text-align:center;">
                        No income records found
                    </td>
                </tr>
            `;
            return;
        }

        incomes.forEach((income, index) => {
            table.innerHTML += `
                <tr>
                    <td>${index + 1}</td>   <!-- SERIAL NUMBER -->
                    <td>${income.source}</td>
                    <td>₹${income.amount}</td>
                    <td>${income.date}</td>
                    <td>
                        <button class="delete-btn" onclick="deleteIncome(${income.id})">
                        Delete
                        </button>
                    </td>
                </tr>
            `;
        });

    } catch (error) {
        console.error("Error loading income:", error);
    }
}


// -------------------- Delete Income --------------------
async function deleteIncome(id) {

    const confirmDelete = confirm("Delete this income?");

    if (!confirmDelete) return;

    try {
        await fetch(`http://127.0.0.1:8000/income/${id}`, {
            method: "DELETE"
        });

        loadIncome(); // refresh after delete

    } catch (error) {
        console.error("Error deleting income:", error);
        alert("Failed to delete income");
    }
}


// Initial load
loadIncome();