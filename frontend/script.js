const API_BASE = "http://127.0.0.1:5000";

// ==============================
// 💬 ADD MESSAGE TO CHAT
// ==============================
function addMessage(text, className) {
    const chatBox = document.getElementById("chatBox");
    const msg = document.createElement("div");
    msg.className = className;
    msg.innerText = text;
    chatBox.appendChild(msg);
    chatBox.scrollTop = chatBox.scrollHeight;
}


// ==============================
// 📤 UPLOAD FILE
// ==============================
async function uploadFile() {
    const fileInput = document.getElementById("fileInput");

    if (!fileInput.files[0]) {
        alert("Select file first!");
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    addMessage("Uploading file...", "bot");

    const res = await fetch(`${API_BASE}/upload`, {
        method: "POST",
        body: formData
    });

    const data = await res.json();
    addMessage(data.message || "Upload done", "bot");

    // ✅ Refresh document list after upload
    loadDocuments();
}


// ==============================
// 🤖 ASK QUESTION
// ==============================
async function askQuestion() {
    const input = document.getElementById("questionInput");
    const question = input.value;

    if (!question) return;

    addMessage(question, "user");

    const res = await fetch(`${API_BASE}/query`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ question })
    });

    const data = await res.json();

    // ✅ UPDATED: SHOW ANSWER + SOURCES
    addMessage(
        (data.answer || "No answer") + 
        "\n\n📄 Sources: " + ((data.sources || []).join(", ") || "None"),
        "bot"
    );

    input.value = "";
}


// ==============================
// 📜 LOAD CHAT HISTORY
// ==============================
async function loadHistory() {
    const res = await fetch(`${API_BASE}/history`);
    const data = await res.json();

    const chatBox = document.getElementById("chatBox");
    chatBox.innerHTML = "";

    data.reverse().forEach(chat => {
        addMessage(chat.question, "user");

        // ✅ Include sources in history too
        addMessage(
            (chat.answer || "") + 
            "\n\n📄 Sources: " + ((chat.sources || []).join(", ") || "None"),
            "bot"
        );
    });
}


// ==============================
// 📂 LOAD DOCUMENTS
// ==============================
async function loadDocuments() {
    const res = await fetch(`${API_BASE}/documents`);
    const data = await res.json();

    const docList = document.getElementById("docList");
    docList.innerHTML = "";

    data.forEach(doc => {
        const div = document.createElement("div");

        div.innerHTML = `
            ${doc.filename}
            <button onclick="deleteDoc('${doc.filename}')">Delete</button>
        `;

        docList.appendChild(div);
    });
}


// ==============================
// 🗑️ DELETE DOCUMENT
// ==============================
async function deleteDoc(filename) {
    await fetch(`${API_BASE}/delete/${filename}`, {
        method: "DELETE"
    });

    // ✅ Refresh document list
    loadDocuments();
}


// ==============================
// 🚀 LOAD EVERYTHING ON START
// ==============================
window.onload = () => {
    loadHistory();
    loadDocuments();
};