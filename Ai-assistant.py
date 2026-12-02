<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Assistant // Command Interface</title>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg: #0b1120;
            --card: #111827;
            --accent: #38bdf8;
            --accent-hover: #0284c7;
            --text: #f8fafc;
            --muted: #94a3b8;
            --border: #1e293b;
            --success: #10b981;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Plus Jakarta Sans', sans-serif;
        }

        body {
            background-color: var(--bg);
            color: var(--text);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            padding: 20px;
        }

        .container {
            width: 100%;
            max-width: 850px;
            display: flex;
            flex-direction: column;
            gap: 16px;
        }

        header {
            background: var(--card);
            border: 1px solid var(--border);
            padding: 18px 24px;
            border-radius: 16px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 12px;
        }

        .brand h1 {
            font-size: 1.35rem;
            color: var(--accent);
            letter-spacing: 0.5px;
        }

        .brand p {
            font-size: 0.85rem;
            color: var(--muted);
        }

        .header-controls {
            display: flex;
            align-items: center;
            gap: 10px;
            flex-wrap: wrap;
        }

        .mode-bar {
            display: flex;
            gap: 6px;
            flex-wrap: wrap;
        }

        .mode-btn {
            background: #1e293b;
            color: var(--text);
            border: 1px solid #334155;
            padding: 7px 13px;
            border-radius: 20px;
            cursor: pointer;
            font-size: 0.82rem;
            font-weight: 600;
            transition: 0.2s;
        }

        .mode-btn.active {
            background: var(--accent);
            color: #0f172a;
            border-color: var(--accent);
        }

        .key-toggle-btn {
            background: #1e293b;
            color: var(--accent);
            border: 1px solid var(--accent);
            padding: 7px 13px;
            border-radius: 20px;
            cursor: pointer;
            font-size: 0.82rem;
            font-weight: 600;
            transition: 0.2s;
        }

        .key-toggle-btn:hover {
            background: var(--accent);
            color: #0f172a;
        }

        /* API Key Drawer */
        .api-panel {
            background: var(--card);
            border: 1px solid var(--accent);
            padding: 16px 20px;
            border-radius: 14px;
            display: none;
            flex-direction: column;
            gap: 10px;
        }

        .api-panel.open {
            display: flex;
        }

        .api-panel label {
            font-size: 0.85rem;
            color: var(--muted);
        }

        .api-row {
            display: flex;
            gap: 10px;
        }

        .save-key-btn {
            background: var(--success);
            color: #0f172a;
            border: none;
            padding: 0 18px;
            border-radius: 10px;
            font-weight: 700;
            cursor: pointer;
        }

        .clear-key-btn {
            background: #334155;
            color: var(--text);
            border: none;
            padding: 0 14px;
            border-radius: 10px;
            font-weight: 600;
            cursor: pointer;
        }

        .tools-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 10px;
        }

        .tool-card {
            background: var(--card);
            border: 1px solid var(--border);
            padding: 12px 15px;
            border-radius: 12px;
            cursor: pointer;
            transition: 0.2s;
            text-align: left;
        }

        .tool-card:hover {
            border-color: var(--accent);
            transform: translateY(-2px);
        }

        .tool-card h3 {
            font-size: 0.9rem;
            color: var(--accent);
            margin-bottom: 4px;
        }

        .tool-card p {
            font-size: 0.78rem;
            color: var(--muted);
        }

        .chat-container {
            background: var(--card);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 20px;
            display: flex;
            flex-direction: column;
            height: 430px;
        }

        .messages {
            flex: 1;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 12px;
            padding-right: 6px;
            margin-bottom: 15px;
        }

        .msg {
            padding: 12px 16px;
            border-radius: 12px;
            max-width: 82%;
            line-height: 1.5;
            font-size: 0.95rem;
            white-space: pre-wrap;
        }

        .msg.ai {
            background: #1e293b;
            border-left: 3px solid var(--accent);
            align-self: flex-start;
        }

        .msg.user {
            background: var(--accent-hover);
            color: #fff;
            align-self: flex-end;
        }

        .input-area {
            display: flex;
            gap: 10px;
        }

        input {
            flex: 1;
            background: #0f172a;
            border: 1px solid #334155;
            color: var(--text);
            padding: 12px 16px;
            border-radius: 10px;
            font-size: 0.95rem;
            outline: none;
        }

        input:focus {
            border-color: var(--accent);
        }

        .send-btn {
            background: var(--accent);
            color: #0f172a;
            border: none;
            padding: 0 22px;
            border-radius: 10px;
            font-weight: 700;
            cursor: pointer;
            transition: 0.2s;
        }

        .send-btn:hover {
            background: #7dd3fc;
        }
    </style>
</head>
<body>

<div class="container">
    <header>
        <div class="brand">
            <h1>AI ASSISTANT HUB</h1>
            <p>General Purpose AI Interface • Questions, Writing & Tasks</p>
        </div>
        <div class="header-controls">
            <div class="mode-bar" id="modes">
                <button class="mode-btn active" onclick="selectMode('General', this)">General</button>
                <button class="mode-btn" onclick="selectMode('Formal', this)">Formal</button>
                <button class="mode-btn" onclick="selectMode('Simple', this)">Simple</button>
            </div>
            <button class="key-toggle-btn" id="key-status-btn" onclick="toggleApiPanel()">🔑 API Key</button>
        </div>
    </header>

    <!-- Secure Local API Key Configuration Box -->
    <div class="api-panel" id="api-panel">
        <label for="api-key-input">Enter your Google Gemini API Key (Saved locally in your browser only — never uploaded to GitHub):</label>
        <div class="api-row">
            <input type="password" id="api-key-input" placeholder="Paste AIzaSy... key here">
            <button class="save-key-btn" onclick="saveApiKey()">Save Key</button>
            <button class="clear-key-btn" onclick="clearApiKey()">Clear</button>
        </div>
    </div>

    <div class="tools-grid">
        <div class="tool-card" onclick="useTemplate('Ek clear aur formal letter ya report draft likh kar dein: ')">
            <h3>Draft Letter / Report</h3>
            <p>Structured formal writing</p>
        </div>
        <div class="tool-card" onclick="useTemplate('Is topic ko aasan alfaaz mein samjha dein: ')">
            <h3>Explain Topic</h3>
            <p>Clear step-by-step breakdown</p>
        </div>
        <div class="tool-card" onclick="useTemplate('Is message ka behtareen jawab likh dein: ')">
            <h3>Smart Reply</h3>
            <p>Polite and clear response</p>
        </div>
        <div class="tool-card" onclick="useTemplate('Is kaam ke liye ek short checklist ya plan banayein: ')">
            <h3>Action Checklist</h3>
            <p>Organized steps or ideas</p>
        </div>
    </div>

    <div class="chat-container">
        <div class="messages" id="chat-box">
            <div class="msg ai">Assalam-o-Alaikum! Kisi bhi sawaal ya kaam ke liye yahan likhein. Upar se response mode chuna ja sakta hai.</div>
        </div>
        <div class="input-area">
            <input type="text" id="prompt-input" placeholder="Apna sawaal ya kaam yahan likhein..." onkeypress="if(event.key==='Enter') askAI()">
            <button class="send-btn" onclick="askAI()">Send</button>
        </div>
    </div>
</div>

<script>
    let currentMode = "General";

    const modeInstructions = {
        "General": "Be helpful, clear, and direct.",
        "Formal": "Use a respectful, formal, and well-structured tone.",
        "Simple": "Explain clearly in simple, everyday language without heavy jargon."
    };

    // Check API key status on page load
    window.addEventListener('DOMContentLoaded', () => {
        updateKeyButtonUI();
        if (!localStorage.getItem('gemini_api_key')) {
            document.getElementById('api-panel').classList.add('open');
        }
    });

    function toggleApiPanel() {
        document.getElementById('api-panel').classList.toggle('open');
    }

    function updateKeyButtonUI() {
        const savedKey = localStorage.getItem('gemini_api_key');
        const btn = document.getElementById('key-status-btn');
        if (savedKey) {
            btn.innerText = "✅ Key Saved";
            btn.style.borderColor = "#10b981";
            btn.style.color = "#10b981";
        } else {
            btn.innerText = "🔑 Set API Key";
            btn.style.borderColor = "#38bdf8";
            btn.style.color = "#38bdf8";
        }
    }

    function saveApiKey() {
        const keyInput = document.getElementById('api-key-input');
        const val = keyInput.value.trim();
        if (!val) {
            alert("Pehle apni Gemini API key paste karein.");
            return;
        }
        localStorage.setItem('gemini_api_key', val);
        keyInput.value = '';
        document.getElementById('api-panel').classList.remove('open');
        updateKeyButtonUI();
        addMessage("API Key browser mein safely save ho gayi hai. Ab aap sawaal pooch sakte hain.", 'ai');
    }

    function clearApiKey() {
        localStorage.removeItem('gemini_api_key');
        document.getElementById('api-key-input').value = '';
        updateKeyButtonUI();
        addMessage("Saved API Key remove kar di gayi hai.", 'ai');
    }

    function selectMode(mode, btn) {
        currentMode = mode;
        document.querySelectorAll('.mode-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        addMessage(`Mode set to ${mode}.`, 'ai');
    }

    function useTemplate(text) {
        const input = document.getElementById('prompt-input');
        input.value = text;
        input.focus();
    }

    function addMessage(text, type) {
        const box = document.getElementById('chat-box');
        const div = document.createElement('div');
        div.className = `msg ${type}`;
        div.innerText = text;
        box.appendChild(div);
        box.scrollTop = box.scrollHeight;
        return div;
    }

    async function askAI() {
        const input = document.getElementById('prompt-input');
        const userText = input.value.trim();
        if (!userText) return;

        const apiKey = localStorage.getItem('gemini_api_key');
        if (!apiKey) {
            document.getElementById('api-panel').classList.add('open');
            addMessage("⚠️ Pehle upar wale box mein apni Gemini API Key paste karke Save karein.", 'ai');
            return;
        }

        addMessage(userText, 'user');
        input.value = '';

        const loadingMsg = addMessage("Processing...", 'ai');

        try {
            const response = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=${apiKey}`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    contents: [{
                        parts: [{
                            text: `${modeInstructions[currentMode]} Reply in the language used by the user.\n\nRequest: ${userText}`
                        }]
                    }]
                })
            });

            const data = await response.json();
            if (data.error) {
                loadingMsg.innerText = `API Error: ${data.error.message}`;
                return;
            }
            const reply = data.candidates?.[0]?.content?.parts?.[0]?.text || "Jawab hasil nahi ho saka.";
            loadingMsg.innerText = reply;
        } catch (error) {
            loadingMsg.innerText = "Network error aaya hai. Internet connection check karein.";
        }
    }
</script>

</body>
</html>