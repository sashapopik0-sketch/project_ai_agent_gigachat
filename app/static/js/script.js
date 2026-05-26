function scrollToBottom() {
    const chatList = document.getElementById('chat-container');
    chatList.scrollTop = chatList.scrollHeight;
}

document.addEventListener('DOMContentLoaded', scrollToBottom);

function addMessage(text, role) {
    const chatList = document.getElementById('chat-block');
    const li = document.createElement('li');
    li.className = role;
    li.textContent = text;
    chatList.appendChild(li);
    scrollToBottom();
}

const inputUser = document.getElementById('inputMessage');
const buttonSend = document.getElementById('sendBtn');

buttonSend.disabled = true;

inputUser.addEventListener('input', () => {
    buttonSend.disabled = inputUser.value.trim() === '';
});

async function thinkMessage(status) {
    if (status === 'thinking') {
        const chatList = document.getElementById('chat-block');
        const li = document.createElement('li');

        buttonSend.disabled = true;

        li.className = 'messageThinking';   

        li.textContent = "Думаю..."
        chatList.appendChild(li);
        scrollToBottom();
    } else {
        thinkMes = document.querySelector('.messageThinking');
        thinkMes.remove();
    }
}

async function sendPrompt() {
    
    const input = document.getElementById('inputMessage').value;
    const form = document.getElementById('promptForm');

    const res_csrf = await fetch('/csrf-token')
    const { csrftoken } = await res_csrf.json()

    await fetch('/api_save_message', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': csrftoken
        },
        body: JSON.stringify({ message: input }),
    }).then(response => response.json());
    addMessage(input, `messageUser`);
    thinkMessage('thinking');

    form.reset();
    scrollToBottom();

    const res = await fetch('/api_get_response', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' }
    });
    const data = await res.json();

    thinkMessage('done');
    if (data.status === "ok") {
        const chatList = document.getElementById('chat-block');
        responseMessage = marked.parse(data.response)
        chatList.innerHTML += responseMessage;
        scrollToBottom();
    } else {
        throw new Error("Ошибка сервера")
    }

}

inputUser.addEventListener('keydown', (event) => {
    if (event.key === 'Enter') {
        event.preventDefault();
        if (inputUser.value.trim() === '') {
            alert("Пустое сообщение")
            return;
        }
        sendPrompt()
    }
})

document.getElementById('sendBtn').addEventListener('click', sendPrompt);




