async function sendMessage() {
    const input = document.getElementById("user-input");
    const message = input.value;

    const chatBox = document.getElementById("chat-box");
    chatBox.innerHTML += "<p><b>You:</b> " + message + "</p>";

    try {
        const response = await fetch("http://127.0.0.1:5000/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: message })
        });

        const data = await response.json();
        chatBox.innerHTML += "<p><b>Bot:</b> " + data.reply + "</p>";
    } catch (error) {
        chatBox.innerHTML += "<p style='color:red;'><b>Error:</b> Cannot connect to server</p>";
    }

    input.value = "";
}

function openDashboard() {
    alert("Dashboard graph will open in Python window.");
    fetch("http://127.0.0.1:5000/dashboard");
}