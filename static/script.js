async function uploadPDF() {
    const fileInput = document.getElementById("pdfFile");
    const status = document.getElementById("status");

    if (!fileInput.files.length) {
        alert("Please select a PDF");
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    const response = await fetch("/upload-pdf/", {
        method: "POST",
        body: formData
    });

    const result = await response.json();
    status.innerText = result.message || result.error;
}

async function askQuestion() {
    const input = document.getElementById("question");
    const chatBox = document.getElementById("chatBox");
    const question = input.value;

    if (!question) return;

    // Show user message
    chatBox.innerHTML += `<div class="user">${question}</div>`;
    input.value = "";

    // Create empty bot message container
    const botDiv = document.createElement("div");
    botDiv.className = "bot";
    chatBox.appendChild(botDiv);
    chatBox.scrollTop = chatBox.scrollHeight;

    const response = await fetch("/ask/?question=" + encodeURIComponent(question), {
        method: "POST"
    });

    const result = await response.json();

    const fullText =
        result.answer +
        `\n\nConfidence: ${result.confidence}`;

    // Typing effect
    let index = 0;
    function typeEffect() {
        if (index < fullText.length) {
            botDiv.innerHTML += fullText.charAt(index) === "\n"
                ? "<br>"
                : fullText.charAt(index);
            index++;
            chatBox.scrollTop = chatBox.scrollHeight;
            setTimeout(typeEffect, 15); // typing speed
        }
    }

    typeEffect();
}

function toggleTheme() {
    const body = document.body;
    const btn = document.querySelector(".theme-toggle");

    body.classList.toggle("dark");

    if (body.classList.contains("dark")) {
        btn.innerText = "🌞 Light Mode";
        localStorage.setItem("theme", "dark");
    } else {
        btn.innerText = "🌙 Dark Mode";
        localStorage.setItem("theme", "light");
    }
}

// Load saved theme
window.onload = () => {
    const savedTheme = localStorage.getItem("theme");
    const btn = document.querySelector(".theme-toggle");

    if (savedTheme === "dark") {
        document.body.classList.add("dark");
        btn.innerText = "🌞 Light Mode";
    }
};

