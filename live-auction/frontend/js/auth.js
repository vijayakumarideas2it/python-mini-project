
const loginForm = document.getElementById("loginForm");

loginForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    const errorMessage = document.getElementById("errorMessage");

    errorMessage.textContent = "";

    try {

        const response = await fetch(`${API_BASE_URL}/accounts/login/`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                username: username,
                password: password
            })

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error("Invalid username or password");
        }

        // Store JWT tokens
        localStorage.setItem("access_token", data.access);
        localStorage.setItem("refresh_token", data.refresh);

        // Redirect to dashboard
        window.location.href = "dashboard.html";

    } catch (error) {

        errorMessage.textContent = error.message;

    }

});
