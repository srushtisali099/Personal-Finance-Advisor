const form = document.getElementById("registerForm");

form.addEventListener("submit", async function (e) {

    e.preventDefault();

    const user = {

        name: document.getElementById("name").value,

        email: document.getElementById("email").value,

        password: document.getElementById("password").value

    };

    try {

        const response = await fetch("http://127.0.0.1:8000/register", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify(user)

        });

        const data = await response.json();

        document.getElementById("message").innerText = data.message;

        if(data.message==="User registered successfully"){

            window.location.href="/login";

        }

    }

    catch(error){

        console.log(error);

    }

});