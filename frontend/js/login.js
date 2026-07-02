const form = document.getElementById("loginForm");

form.addEventListener("submit", async function (e) {

    e.preventDefault();

    const user = {

        email: document.getElementById("email").value,

        password: document.getElementById("password").value

    };

    try {

        const response = await fetch("http://127.0.0.1:8000/login", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify(user)

        });

        const data = await response.json();

        document.getElementById("message").innerText = data.message;

        if (data.message === "Login successful") {

            localStorage.setItem("user", JSON.stringify(data.user));

            window.location.href = "/dashboard";

        }

    }

    catch (error) {

        console.log(error);

    }

});