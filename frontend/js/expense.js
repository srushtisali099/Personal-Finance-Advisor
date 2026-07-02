const user = JSON.parse(localStorage.getItem("user"));

if (!user) {
    window.location.href = "/login";
}

document.getElementById("username").innerText = user.name;


// ---------------- Logout ----------------
document.getElementById("logoutBtn").addEventListener("click", function () {
    localStorage.removeItem("user");
    window.location.href = "/login";
});


// ---------------- Add Expense ----------------
document.getElementById("expenseForm").addEventListener("submit", async function (e) {

    e.preventDefault();

    const category = document.getElementById("category").value;
    const description = document.getElementById("description").value;
    const amount = document.getElementById("amount").value;
    const date = document.getElementById("date").value;

    try {
        const response = await fetch("http://127.0.0.1:8000/expense", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                user_id: user.id,
                category: category,
                description: description,
                amount: parseFloat(amount),
                date: date
            })
        });

        const data = await response.json();

        alert(data.message);

        document.getElementById("expenseForm").reset();

        loadExpenses();

    } catch (error) {
        console.error("Error adding expense:", error);
        alert("Failed to add expense");
    }
});


// ---------------- Load Expenses (ONLY logged-in user + SN) ----------------
async function loadExpenses() {

    try {
        const response = await fetch(
            `http://127.0.0.1:8000/expense/${user.id}`
        );

        const expenses = await response.json();

        const table = document.getElementById("expenseTable");

        table.innerHTML = "";

        if (!expenses || expenses.length === 0) {
            table.innerHTML = `
                <tr>
                    <td colspan="6" style="text-align:center;">
                        No expense records found
                    </td>
                </tr>
            `;
            return;
        }

        expenses.forEach((expense, index) => {

            table.innerHTML += `
                <tr>
                    <td>${index + 1}</td>   <!-- SERIAL NUMBER -->
                    <td>${expense.category}</td>
                    <td>${expense.description}</td>
                    <td>₹${expense.amount}</td>
                    <td>${expense.date}</td>
                    <td>
                        <button class="delete-btn" onclick="deleteExpense(${expense.id})">
                            Delete
                        </button>
                    </td>
                </tr>
            `;
        });

    } catch (error) {
        console.error("Error loading expenses:", error);
    }
}


// ---------------- Delete Expense ----------------
async function deleteExpense(id) {

    const confirmDelete = confirm("Delete this expense?");

    if (!confirmDelete) return;

    try {
        await fetch(`http://127.0.0.1:8000/expense/${id}`, {
            method: "DELETE"
        });

        loadExpenses();

    } catch (error) {
        console.error("Error deleting expense:", error);
        alert("Failed to delete expense");
    }
}


// Initial load
loadExpenses();