const API = "http://127.0.0.1:8000";

// Load dashboard
async function loadDashboard() {
    const res = await fetch(`${API}/dashboard`);
    const data = await res.json();

    document.getElementById("output").innerText =
        JSON.stringify(data, null, 2);
}

// Add customer
async function addCustomer() {
    const customer = {
        name: "Test User",
        phone: "9999999999",
        email: "test@gmail.com"
    };

    const res = await fetch(`${API}/customers`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(customer)
    });

    const data = await res.json();

    document.getElementById("output").innerText =
        JSON.stringify(data, null, 2);
}