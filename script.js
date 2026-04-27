function generate() {
    fetch('http://127.0.0.1:5000/generate', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            skills: document.getElementById('skills').value,
            experience: document.getElementById('experience').value,
            role: document.getElementById('role').value
        })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById('output').innerText = data.result;
    });
}
